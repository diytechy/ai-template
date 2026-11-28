"""The checker census, driven: every shipped checker run as the harness runs it.

The harness reads a checker's verdict from a process's exit code, so each case
runs the checker as a subprocess on a fresh tree, with git discovery fenced at
that tree (and no inherited git variable) so no enclosing repository lends it
a history. The table, and the in-process checks that every shipped checker has
a case, are `test_checker_census.py`'s. Registered in `tests/conftest.py`'s
`SLOW_MODULES`: about seventy-five interpreter starts.

Implements: TC-613
"""

import os
import subprocess
import sys

import pytest

from conftest import SCRIPTS, augment_env
from test_checker_census import ABSENT, ADVISORY, CARVE_OUTS, FAILURE_LABEL, plant
from test_checker_census import TRACE_PROMOTED, TRACE_RUNS, labels_on


def run_checker(checker, argv, root):
    """`(exit code, stdout + stderr)` of one checker run in `root`."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env["GIT_CEILING_DIRECTORIES"] = str(root.parent)
    proc = subprocess.run(
        [sys.executable, str(SCRIPTS / (checker + ".py")), *argv],
        cwd=str(root),
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        stdin=subprocess.DEVNULL,
        env=augment_env(env),
    )
    return proc.returncode, proc.stdout + proc.stderr


@pytest.mark.parametrize("checker", sorted(ABSENT))
def test_an_absent_optional_input_exits_zero_and_is_named(checker, tmp_path):
    files, runs = ABSENT[checker]
    plant(tmp_path, files)
    for argv, phrase in runs:
        code, out = run_checker(checker, argv, tmp_path)
        assert (code, phrase in out, FAILURE_LABEL.findall(out)) == (0, True, []), (
            argv,
            out,
        )


@pytest.mark.parametrize("checker", sorted(ADVISORY))
def test_an_advisory_finding_leaves_the_exit_code_alone(checker, tmp_path):
    case = ADVISORY[checker]
    plant(tmp_path, case.files)
    code, out = run_checker(checker, case.plain, tmp_path)
    assert (code, case.finding in out, FAILURE_LABEL.findall(out)) == (0, True, []), out
    if case.strict is not None:
        code, out = run_checker(checker, case.strict, tmp_path)
        assert code == case.strict_exit, out


@pytest.mark.parametrize("checker", sorted(CARVE_OUTS))
def test_a_carve_out_fails_as_its_reason_argues(checker, tmp_path):
    for argv, exit_code, phrase in CARVE_OUTS[checker].runs:
        code, out = run_checker(checker, argv, tmp_path)
        assert (code, phrase in out) == (exit_code, True), (argv, out)


@pytest.mark.parametrize("name", sorted(TRACE_PROMOTED))
def test_the_traceability_check_labels_a_class_by_the_flags_that_promote_it(
    name, tmp_path
):
    """Each class the traceability check's strict flags promote, alone, under
    every argument set it runs with: its line carries its gate word, and the
    run fails, exactly when a flag in the set promotes it; otherwise the
    advisory label, at exit 0."""
    case = TRACE_PROMOTED[name]
    plant(tmp_path, case.files)
    for argv in TRACE_RUNS:
        promoted = bool(case.flags & set(argv))
        code, out = run_checker("trace", argv, tmp_path)
        want = case.gated if promoted else {"WARNING (advisory)"}
        assert (code, labels_on(out, case.fragment)) == (int(promoted), want), (
            argv,
            out,
        )
