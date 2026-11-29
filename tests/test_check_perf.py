"""check_perf.py: the kit-owned, stdlib comparator for performance budgets
(process.md §9). It compares product-emitted metrics against the budgets
registry + a committed baseline — absolute breach and regression — gating only
hard (Gate=fail) breaches in the run tier, and degrades to a skip when metrics
or budgets are absent.

Implements: TC-014
"""

import json
import re
import sys

from conftest import load_script, make_minimal_project, run_py

PB_HEADER = "PB-ID,Metric,Refs,Budget,Unit,Tolerance,Direction,Tier,Gate,Owner,Notes\n"


def pb_row(
    pid,
    budget,
    tol="10%",
    direction="lower-better",
    tier="Full",
    gate="fail",
    refs="SR-001",
):
    return "{},Metric {},{},{},MiB,{},{},{},{},Integration,note\n".format(
        pid, pid, refs, budget, tol, direction, tier, gate
    )


def write_budgets(root, *rows):
    (root / "docs" / "requirements" / "performance-budgets.csv").write_text(
        PB_HEADER + "".join(rows), encoding="utf-8"
    )


def write_metrics(root, data):
    (root / "docs" / "test" / "perf-metrics.json").write_text(
        json.dumps(data), encoding="utf-8"
    )


def write_baseline(root, data):
    (root / "docs" / "test" / "perf-baseline.json").write_text(
        json.dumps(data), encoding="utf-8"
    )


def perf_report(root):
    return (root / "docs" / "test" / "perf-report.md").read_text(encoding="utf-8")


# --- CLI behavior on a real scaffold -----------------------------------------


def test_no_real_budgets_passes(scaffold):
    # A fresh scaffold has only the PB-000 placeholder -> nothing to compare.
    proc = run_py(["scripts/check_perf.py"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "no performance budgets" in proc.stdout
    # LLR-014: an absent budget registry holds no budgets either.
    (scaffold / "docs" / "requirements" / "performance-budgets.csv").unlink()
    proc = run_py(["scripts/check_perf.py"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "no performance budgets" in proc.stdout


def test_budgets_present_but_no_metrics_skips(scaffold):
    write_budgets(scaffold, pb_row("PB-001", 500))
    proc = run_py(["scripts/check_perf.py", "--tier", "full"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "SKIP" in proc.stdout and "no metrics" in proc.stdout
    # The SKIP line names where the metrics were expected.
    assert "perf-metrics.json" in proc.stdout, proc.stdout


def test_absolute_breach_fails_when_gate_fail(scaffold):
    write_budgets(scaffold, pb_row("PB-001", 500, gate="fail", tier="Full"))
    write_metrics(scaffold, {"PB-001": 560})
    proc = run_py(["scripts/check_perf.py", "--tier", "full"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "FAIL" in proc.stdout and "PB-001" in proc.stdout
    assert "exceeds budget 500MiB" in perf_report(scaffold)


def test_absolute_breach_only_warns_when_gate_warn(scaffold):
    write_budgets(scaffold, pb_row("PB-001", 500, gate="warn", tier="Full"))
    write_metrics(scaffold, {"PB-001": 560})
    proc = run_py(["scripts/check_perf.py", "--tier", "full"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "WARN" in proc.stdout


def test_within_tolerance_regression_passes(scaffold):
    write_budgets(scaffold, pb_row("PB-001", 1000, tol="10%", gate="fail"))
    write_baseline(scaffold, {"PB-001": 500})
    write_metrics(scaffold, {"PB-001": 540})  # +8% < 10%, and well under budget
    proc = run_py(["scripts/check_perf.py", "--tier", "full"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "OK" in proc.stdout


def test_regression_beyond_tolerance_fails_when_gate_fail(scaffold):
    # Under the absolute budget (1000) but +20% over baseline 500 (> 10% band).
    write_budgets(scaffold, pb_row("PB-001", 1000, tol="10%", gate="fail"))
    write_baseline(scaffold, {"PB-001": 500})
    write_metrics(scaffold, {"PB-001": 600})
    proc = run_py(["scripts/check_perf.py", "--tier", "full"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "regressed vs baseline 500MiB" in perf_report(scaffold)


def test_tier_scopes_which_budgets_gate(scaffold):
    # A Release-tier Gate=fail breach is out of scope at full (passes) and in
    # scope at release (fails) — size gates at full, runtime warns at release.
    write_budgets(scaffold, pb_row("PB-001", 500, tier="Release", gate="fail"))
    write_metrics(scaffold, {"PB-001": 560})
    at_full = run_py(["scripts/check_perf.py", "--tier", "full"], cwd=scaffold)
    assert at_full.returncode == 0, at_full.stdout + at_full.stderr
    at_release = run_py(["scripts/check_perf.py", "--tier", "release"], cwd=scaffold)
    assert at_release.returncode == 1, at_release.stdout + at_release.stderr


def test_malformed_metric_value_fails_hard_gated_row(scaffold):
    # M-41: a metrics file PRESENT with a non-numeric value on a Gate=fail row
    # is a FAIL naming the row and the malformed value — a hard gate must not
    # quietly stop measuring. (A metric truly absent from the file stays SKIP;
    # a wholly absent metrics file stays the loud whole-run SKIP above.)
    write_budgets(scaffold, pb_row("PB-001", 500, gate="fail", tier="Full"))
    write_metrics(scaffold, {"PB-001": "480ms"})
    proc = run_py(["scripts/check_perf.py", "--tier", "full"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "FAIL" in proc.stdout and "PB-001" in proc.stdout
    assert "480ms" in proc.stdout, "the malformed value must be named"
    assert "non-numeric" in perf_report(scaffold)


def test_malformed_metric_value_warns_when_gate_warn(scaffold):
    # Gate=warn keeps its warn-only contract for the same malformation.
    write_budgets(scaffold, pb_row("PB-001", 500, gate="warn", tier="Full"))
    write_metrics(scaffold, {"PB-001": {"value": "oops"}})
    proc = run_py(["scripts/check_perf.py", "--tier", "full"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "WARN" in proc.stdout and "PB-001" in proc.stdout
    assert "oops" in proc.stdout


def test_gated_skip_prints_per_row_warn_line(scaffold):
    # A Gate=fail row with NO measurement this run stays a SKIP (exit 0 —
    # absent-metric semantics unchanged) but is announced per-row instead of
    # being folded silently into the summary count.
    write_budgets(scaffold, pb_row("PB-001", 500, gate="fail", tier="Full"))
    write_metrics(scaffold, {"PB-999": 1})
    proc = run_py(["scripts/check_perf.py", "--tier", "full"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "WARN" in proc.stdout and "PB-001" in proc.stdout
    assert "no measurement" in proc.stdout and "SKIP" in proc.stdout


def test_an_unmeasured_budget_gets_its_own_line_only_when_fail_level(scaffold):
    # Of two in-tier budgets with no measurement this run, the fail-level one
    # is announced on its own line; the warn-level one prints no line of its
    # own and is only counted among the summary's skips.
    write_budgets(
        scaffold,
        pb_row("PB-001", 500, gate="fail", tier="Full"),
        pb_row("PB-002", 500, gate="warn", tier="Full"),
    )
    write_metrics(scaffold, {"PB-999": 1})
    proc = run_py(["scripts/check_perf.py", "--tier", "full"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    lines = proc.stdout.strip().splitlines()
    unmeasured = [ln for ln in lines if "PB-001" in ln and "no measurement" in ln]
    assert unmeasured, lines
    # Its own line is a WARN line marked as a skip, and the summary counts it
    # among the skips, not the warnings.
    assert unmeasured[0].startswith("check_perf: WARN - PB-001 "), unmeasured
    assert unmeasured[0].endswith("(SKIP)"), unmeasured
    assert not [ln for ln in lines if "PB-002" in ln], lines
    assert "0 fail, 0 warn, 2 skip(no metric)" in lines[-1], lines


def test_update_baseline_writes_file(scaffold):
    write_budgets(scaffold, pb_row("PB-001", 500))
    write_metrics(scaffold, {"PB-001": 488, "PB-002": 12})
    proc = run_py(["scripts/check_perf.py", "--update-baseline"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    saved = json.loads(
        (scaffold / "docs" / "test" / "perf-baseline.json").read_text(encoding="utf-8")
    )
    assert saved == {"PB-001": 488.0, "PB-002": 12.0}


def test_update_baseline_with_no_metrics_refuses_and_writes_nothing(scaffold):
    # The baseline update compares nothing; with no metrics to write from it
    # says it cannot update, naming where the metrics were expected, exits 1
    # and writes neither a baseline nor a report.
    write_budgets(scaffold, pb_row("PB-001", 500))
    proc = run_py(["scripts/check_perf.py", "--update-baseline"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "cannot update baseline - no metrics at" in proc.stdout, proc.stdout
    assert "perf-metrics.json" in proc.stdout, proc.stdout
    assert not (scaffold / "docs" / "test" / "perf-baseline.json").exists()
    assert not (scaffold / "docs" / "test" / "perf-report.md").exists()


def test_the_report_rows_each_in_tier_budget_and_names_each_fail_and_warn_reason(
    scaffold,
):
    # A run that reaches a comparison writes the report: one table row per
    # in-tier budget (status, id, metric, measured, baseline, delta, budget,
    # direction, gate), then a finding naming the reason for each FAIL and
    # each WARN. Each breaching budget's console line names its status, id,
    # metric and the reason. The out-of-tier budget has no row.
    write_budgets(
        scaffold,
        pb_row("PB-001", 500, gate="fail", tier="Full"),
        pb_row("PB-002", 500, gate="warn", tier="Full"),
        pb_row("PB-003", 500, gate="fail", tier="Release"),
    )
    write_baseline(scaffold, {"PB-001": 400})
    write_metrics(scaffold, {"PB-001": 560, "PB-002": 520, "PB-003": 900})
    proc = run_py(["scripts/check_perf.py", "--tier", "full"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    lines = proc.stdout.strip().splitlines()
    fail_reason = "exceeds budget 500MiB; regressed vs baseline 400MiB"
    assert f"check_perf: FAIL - PB-001 Metric PB-001: {fail_reason}" in lines, lines
    assert "check_perf: WARN - PB-002 Metric PB-002: exceeds budget 500MiB" in lines
    report = perf_report(scaffold)
    rows = [ln for ln in report.splitlines() if re.match(r"\| \w+ \| PB-\d", ln)]
    assert rows == [
        "| FAIL | PB-001 | Metric PB-001 | 560MiB | 400MiB | +160 (+40.0%) "
        "| 500MiB | ↓ | fail |",
        "| WARN | PB-002 | Metric PB-002 | 520MiB | — | — | 500MiB | ↓ | warn |",
    ], rows
    assert f"- **FAIL** PB-001 — {fail_reason}" in report, report
    assert "- **WARN** PB-002 — exceeds budget 500MiB" in report, report


def test_the_report_is_rewritten_whole_at_the_location_given(scaffold):
    # The report replaces whatever the location held, at the location the run
    # is given and otherwise at its default (WI-1025: the report body's clauses,
    # moved to LLR-014).
    write_budgets(scaffold, pb_row("PB-001", 500, gate="warn", tier="Full"))
    write_metrics(scaffold, {"PB-001": 520})
    default = scaffold / "docs" / "test" / "perf-report.md"
    given = scaffold / "elsewhere-report.md"
    given.write_text("A LINE AN EARLIER RUN LEFT\n", encoding="utf-8")
    argv = ["scripts/check_perf.py", "--tier", "full", "--report", str(given)]
    proc = run_py(argv, cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    text = given.read_text(encoding="utf-8")
    assert "A LINE AN EARLIER RUN LEFT" not in text and "| WARN | PB-001 |" in text, (
        text
    )
    assert not default.exists()
    proc = run_py(["scripts/check_perf.py", "--tier", "full"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "| WARN | PB-001 |" in default.read_text(encoding="utf-8")


def test_the_no_budgets_no_metrics_and_baseline_update_runs_write_no_report(
    scaffold,
):
    # Only a run that reaches a comparison writes the report.
    report = scaffold / "docs" / "test" / "perf-report.md"
    no_budgets = run_py(["scripts/check_perf.py"], cwd=scaffold)
    assert no_budgets.returncode == 0, no_budgets.stdout + no_budgets.stderr
    assert "no performance budgets" in no_budgets.stdout
    assert not report.exists()
    write_budgets(scaffold, pb_row("PB-001", 500))
    no_metrics = run_py(["scripts/check_perf.py", "--tier", "full"], cwd=scaffold)
    assert no_metrics.returncode == 0, no_metrics.stdout + no_metrics.stderr
    assert "SKIP" in no_metrics.stdout
    assert not report.exists()
    write_metrics(scaffold, {"PB-001": 488})
    update = run_py(["scripts/check_perf.py", "--update-baseline"], cwd=scaffold)
    assert update.returncode == 0, update.stdout + update.stderr
    assert not report.exists()
    compared = run_py(["scripts/check_perf.py", "--tier", "full"], cwd=scaffold)
    assert compared.returncode == 0, compared.stdout + compared.stderr
    assert report.exists()


# --- the comparison's lines, in-process -----------------------------------------


def _docs_tree(root):
    """The two directories the comparator reads under `--root`, and nothing
    else: no scaffold is needed for a comparison's console lines."""
    (root / "docs" / "requirements").mkdir(parents=True)
    (root / "docs" / "test").mkdir(parents=True)
    return root


def _compare(root, monkeypatch, capsys, tier="full"):
    """Run the comparator's main in-process over `root`; return its exit code
    and its console lines."""
    perf = load_script("check_perf")
    monkeypatch.setattr(perf, "_utf8_console", lambda: None)
    argv = ["check_perf.py", "--root", str(root), "--tier", tier]
    monkeypatch.setattr(sys, "argv", argv)
    try:
        perf.main()
        code = 0
    except SystemExit as exc:
        code = exc.code
    return code, capsys.readouterr().out.strip().splitlines()


def test_a_warn_level_regression_beyond_tolerance_warns_and_does_not_fail(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-014"""
    # Under its absolute budget but +20% over its baseline against a 10% band:
    # the regression is judged at the row's own level, so a warn-level budget
    # prints its WARN line naming the regression and the run exits 0.
    root = _docs_tree(tmp_path)
    write_budgets(root, pb_row("PB-001", 1000, tol="10%", gate="warn"))
    write_baseline(root, {"PB-001": 500})
    write_metrics(root, {"PB-001": 600})
    code, lines = _compare(root, monkeypatch, capsys)
    assert code == 0, lines
    warn = "check_perf: WARN - PB-001 Metric PB-001: regressed vs baseline 500MiB"
    assert warn in lines, lines
    assert lines[-1].startswith("check_perf: OK - 1 in-tier budget(s): 0 fail, 1 warn")


def test_a_failing_run_closes_on_a_fail_summary_counting_only_in_tier_budgets(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-014"""
    # Three budgets in the run's tier (one failing, one warning, one with no
    # measurement) and a fail-level breach in a higher tier: the last line is
    # the FAIL summary, counting the three in-tier budgets and not the fourth.
    root = _docs_tree(tmp_path)
    write_budgets(
        root,
        pb_row("PB-001", 500, gate="fail", tier="Full"),
        pb_row("PB-002", 500, gate="warn", tier="Full"),
        pb_row("PB-003", 500, gate="warn", tier="Full"),
        pb_row("PB-004", 500, gate="fail", tier="Release"),
    )
    write_metrics(root, {"PB-001": 560, "PB-002": 520, "PB-004": 900})
    code, lines = _compare(root, monkeypatch, capsys)
    assert code == 1, lines
    report = root / "docs" / "test" / "perf-report.md"
    assert lines[-1] == (
        "check_perf: FAIL - 3 in-tier budget(s): 1 fail, 1 warn, "
        "1 skip(no metric) -> {}".format(report)
    ), lines
    assert not [ln for ln in lines if "PB-004" in ln], lines


def test_harness_runs_perf_at_g3(scaffold):
    """Implements: TC-014"""
    # A hard-gated breach must fail the DevStg-Impl gate through check.py's perf step.
    make_minimal_project(scaffold)
    write_budgets(scaffold, pb_row("PB-001", 500, gate="fail", tier="Full"))
    write_metrics(scaffold, {"PB-001": 560})
    proc = run_py(
        ["scripts/check.py", "--gate", "DevStg-Impl", "--tier", "full"], cwd=scaffold
    )
    assert proc.returncode != 0
    assert "perf-budgets" in proc.stdout
    assert "RESULT: FAIL" in proc.stdout


def test_perf_step_is_process_layer_in_list(scaffold):
    proc = run_py(["scripts/check.py", "--gate", "DevStg-Impl", "--list"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert any(
        "perf-budgets" in ln and "[process]" in ln for ln in proc.stdout.splitlines()
    )


# --- importable units (no subprocess) ----------------------------------------


def test_evaluate_covers_absolute_regression_tier_and_skip():
    check = load_script("check_perf")
    budgets = [
        # lower-better, over budget, Gate=fail, Full tier
        {
            "PB-ID": "PB-1",
            "Budget": "500",
            "Unit": "MiB",
            "Tolerance": "10%",
            "Direction": "lower-better",
            "Tier": "Full",
            "Gate": "fail",
        },
        # higher-better, below budget, Gate=warn
        {
            "PB-ID": "PB-2",
            "Budget": "1000",
            "Unit": "ops",
            "Tolerance": "5%",
            "Direction": "higher-better",
            "Tier": "Full",
            "Gate": "warn",
        },
        # Release tier -> out of scope at full
        {
            "PB-ID": "PB-3",
            "Budget": "10",
            "Unit": "GiB",
            "Tolerance": "5%",
            "Direction": "lower-better",
            "Tier": "Release",
            "Gate": "fail",
        },
        # No measurement -> SKIP
        {
            "PB-ID": "PB-4",
            "Budget": "100",
            "Unit": "MiB",
            "Tolerance": "10%",
            "Direction": "lower-better",
            "Tier": "Full",
            "Gate": "fail",
        },
    ]
    metrics = {"PB-1": 560, "PB-2": 900, "PB-3": 99}
    results = {r["pid"]: r for r in check.evaluate(budgets, metrics, {}, "full")}
    assert results["PB-1"]["status"] == "FAIL"  # absolute breach, gate fail
    assert results["PB-2"]["status"] == "WARN"  # higher-better breach, gate warn
    assert "PB-3" not in results  # release row not in scope at full
    assert results["PB-4"]["status"] == "SKIP"  # no metric


def test_evaluate_malformed_present_value_is_never_a_silent_skip():
    # M-41 unit view: present-but-non-numeric (the `malformed` map from
    # load_metrics) gates by the row's Gate; truly absent still SKIPs.
    check = load_script("check_perf")
    row = {
        "PB-ID": "PB-1",
        "Budget": "500",
        "Unit": "MiB",
        "Tolerance": "10%",
        "Direction": "lower-better",
        "Tier": "Full",
        "Gate": "fail",
    }
    bad = {"PB-1": "480ms"}
    assert check.evaluate([row], {}, {}, "full", malformed=bad)[0]["status"] == "FAIL"
    warn_row = dict(row, Gate="warn")
    assert (
        check.evaluate([warn_row], {}, {}, "full", malformed=bad)[0]["status"] == "WARN"
    )
    assert check.evaluate([row], {}, {}, "full", malformed={})[0]["status"] == "SKIP"


def test_load_metrics_records_malformed_entries(tmp_path):
    check = load_script("check_perf")
    path = tmp_path / "perf-metrics.json"
    path.write_text(
        json.dumps({"PB-1": 480, "PB-2": "480ms", "PB-3": {"value": None}}),
        encoding="utf-8",
    )
    malformed = {}
    out = check.load_metrics(path, malformed)
    assert out == {"PB-1": 480.0}
    assert malformed == {"PB-2": "480ms", "PB-3": None}
    # Absent file: still the None sentinel, malformed untouched.
    malformed = {}
    assert check.load_metrics(tmp_path / "nope.json", malformed) is None
    assert malformed == {}


def test_regression_uses_direction_and_tolerance():
    check = load_script("check_perf")
    row = {
        "PB-ID": "PB-1",
        "Budget": "",
        "Unit": "MiB",
        "Tolerance": "10%",
        "Direction": "lower-better",
        "Tier": "Full",
        "Gate": "fail",
    }
    base = {"PB-1": 500}
    # +8% is inside the band; +20% is outside.
    assert check.evaluate([row], {"PB-1": 540}, base, "full")[0]["status"] == "OK"
    assert check.evaluate([row], {"PB-1": 600}, base, "full")[0]["status"] == "FAIL"
    # No baseline -> regression can't be computed (and no budget) -> OK.
    assert check.evaluate([row], {"PB-1": 600}, {}, "full")[0]["status"] == "OK"


def test_parse_tolerance_and_in_tier():
    check = load_script("check_perf")
    assert check.parse_tolerance("10%") == ("pct", 0.10)
    assert check.parse_tolerance("5") == ("abs", 5.0)
    assert check.parse_tolerance("") is None
    assert check.in_tier("Full", "full") is True
    assert check.in_tier("Release", "full") is False
    assert check.in_tier("Release", "all") is True
    assert check.in_tier("", "smoke") is False  # blank defaults to Full


def test_update_baseline_merges_and_preserves(tmp_path):
    check = load_script("check_perf")
    baseline = tmp_path / "perf-baseline.json"
    baseline.write_text(json.dumps({"PB-1": 100.0, "PB-9": 9.0}), encoding="utf-8")
    changes = check.update_baseline(baseline, {"PB-1": 120.0, "PB-2": 5.0})
    saved = json.loads(baseline.read_text(encoding="utf-8"))
    # PB-1 updated, PB-2 added, PB-9 (not measured) preserved.
    assert saved == {"PB-1": 120.0, "PB-2": 5.0, "PB-9": 9.0}
    assert ("PB-1", 100.0, 120.0) in changes


# --- release checklist surfacing (process.md §9) -----------------------------


def test_release_checklist_lists_perf_budgets(scaffold):
    """Implements: TC-033"""
    # The warn-tier runtime budgets never fail the gate, so the human release
    # checklist is where they get a tick-box (gen_release_checklist.py §9).
    write_budgets(scaffold, pb_row("PB-001", 512, gate="warn", tier="Release"))
    proc = run_py(["scripts/gen_release_checklist.py"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "PB=1" in proc.stdout
    checklist = (scaffold / "docs" / "release-checklist.md").read_text(encoding="utf-8")
    assert "Performance budgets within allocation" in checklist
    assert "PB-001" in checklist and "≤ 512MiB" in checklist
