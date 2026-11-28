"""The assumption gate names each registry a step reads that the tree lacks.

Each of the gate's four steps prints, on the line before its summary, the
registries it reads that the project tree lacks, in one fixed order; a
registry it does not read is never named, one present under any carrier it is
read from is not named even when it holds no row, and a tree holding every
registry the step reads prints its summary line alone, as before. The line is
no finding: it is not counted and never sets the exit code. In process, so the
smoke tier holds it; the census drives the same command as a process
(`test_checker_census_driven.py`), including the enabled gate's kept failure.

Implements: TC-639
"""

from conftest import load_script
from test_checker_census import FAILURE_LABEL, GATE_READS

GATE = load_script("check_assumption_gate")

# A registry present under its other supported carrier.
ELSEWHERE = {
    "docs/requirements/stakeholder-needs.toml": "docs/requirements/stakeholder-needs.md",
    "docs/requirements/system-requirements.toml": "docs/requirements/system-requirements.csv",
}
POLICY_ON = "[checks]\nassumption_gate = true\n"


def _plant(root, names):
    """`root` holding each of `names`, a file holding no row, or a directory
    for a name ending in a slash."""
    root.mkdir(parents=True)
    for name in names:
        path = root / name
        if name.endswith("/"):
            path.mkdir(parents=True)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("", encoding="utf-8")
    return root


def _files(root):
    return sorted(p.relative_to(root).as_posix() for p in root.rglob("*"))


def _named(step, names):
    return "{}: absent, read as empty: {}".format(step, ", ".join(names))


def _summary(step, gate):
    return "{}: 0 finding(s), the assumption gate is {}".format(
        step, "on" if gate else "off ([checks] assumption_gate), so none fails"
    )


def test_each_step_names_every_registry_it_reads_on_a_tree_holding_none(
    tmp_path, monkeypatch, capsys
):
    for step, reads in GATE_READS.items():
        for gate in (False, True):
            root = _plant(tmp_path / "{}-{}".format(step, gate), [])
            if gate:
                _plant(root / "docs", [])
                (root / "docs" / "process.toml").write_text(POLICY_ON, encoding="utf-8")
                argv = ["--root", str(root), "--step", step]
            else:
                monkeypatch.chdir(root)  # the project root left to its default
                argv = ["--step", step]
            before = _files(root)
            code = GATE.main(argv)
            out = capsys.readouterr()
            assert (code, out.out.splitlines()) == (
                0,
                [_named(step, reads), _summary(step, gate)],
            ), (step, gate, out.out)
            assert FAILURE_LABEL.findall(out.out + out.err) == [], out
            assert _files(root) == before, "the step wrote to the tree"


def test_a_step_names_each_registry_it_reads_that_the_tree_lacks_and_no_other(
    tmp_path, capsys
):
    # The tree holds the step's other registries and none it does not read, so
    # an unread one is absent too and must not be named.
    for step, reads in GATE_READS.items():
        for i, lacking in enumerate(reads):
            root = _plant(
                tmp_path / "{}-{}".format(step, i), [n for n in reads if n != lacking]
            )
            assert GATE.main(["--root", str(root), "--step", step]) == 0
            assert capsys.readouterr().out.splitlines() == [
                _named(step, [lacking]),
                _summary(step, False),
            ], (step, lacking)


def test_a_tree_holding_every_registry_a_step_reads_prints_the_summary_alone(
    tmp_path, capsys
):
    # Each present but holding no row, two under their other carrier: presence
    # is judged through the carrier, never by the `.toml` spelling alone.
    for step, reads in GATE_READS.items():
        root = _plant(tmp_path / step, [ELSEWHERE.get(n, n) for n in reads])
        assert GATE.main(["--root", str(root), "--step", step]) == 0
        assert capsys.readouterr().out == _summary(step, False) + "\n", step
