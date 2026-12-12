"""The light spine: stakeholder needs and open items, no work-item registry
(WI-1012; ADOPTING.md §8).

A repository that declares no work-item layer (`[checks] trajectory_check =
false`) carries its stakeholder needs and its open items alone. Its pending
items reach the operator's page with no work item citing them, and its checks
report no missing placeholder row; with the dial on, the full spine's rule
stands unchanged. An item moves `pending -> ruled -> implemented`.

The test cases are TC-886 (the projection and its renders) and TC-887 (a
bootstrapped light-spine repository), each declared on its tests.
"""

import shutil
import subprocess
from pathlib import Path

import pytest
from conftest import (
    hook_check_lines,
    load_script,
    pin_autocrlf,
    run_py,
    set_process_key,
    skip_without_env_gates,
)

gen = load_script("gen_open_items")
pending = load_script("pending")
status = load_script("traj_status")
ct = load_script("check_trajectory")

OI_REL = "docs/requirements/open-items.toml"


def _queue(work, ois, **kw):
    return ct._kitspine.open_item_queue(
        [{"WI-ID": w, "Status": s, "Predecessors": p} for w, s, p in work],
        [{"OI-ID": o, "Status": s, "Title": o + " title"} for o, s in ois],
        **kw,
    )


def _registry(root, rows):
    path = root / OI_REL
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "".join(
            '[open_item.{o}]\ntitle = "{o} title"\nstatus = "{s}"\n'
            'one_line = "rule {o}"\n\n'.format(o=o, s=s)
            for o, s in rows
        ),
        encoding="utf-8",
    )


def _light(root):
    """Declare the repository's work-item layer off, the light spine's dial."""
    path = root / "docs/process.toml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("[checks]\ntrajectory_check = false\n", encoding="utf-8")


def _section1(root):
    page = gen.render(root)
    return page.split("1 · Pending decisions", 1)[1].split("2 · Acceptance", 1)[0]


# --- TC-886: the projection and its renders -----------------------------------


def test_every_pending_item_is_a_card_when_asked():
    """Implements: TC-886"""
    work = [("WI-1", "queued", "OI-5"), ("WI-2", "deferred", "OI-6")]
    ois = [("OI-5", "pending"), ("OI-6", "pending"), ("OI-7", "ruled")]
    full = _queue(work, ois)
    light = _queue(work, ois, every_pending=True)
    assert [(r["OI-ID"], c) for r, c in full["cards"]] == [("OI-5", ["WI-1"])]
    assert full["uncited"] == ["OI-6"]
    # Every pending item, in id order, beside whatever rows cite it; none uncited.
    assert [(r["OI-ID"], c) for r, c in light["cards"]] == [
        ("OI-5", ["WI-1"]),
        ("OI-6", []),
    ]
    assert light["uncited"] == []
    assert light["held"] == full["held"] == {"WI-1": ["OI-5"]}


def test_the_read_takes_the_projection_from_the_declared_dial(tmp_path):
    """Implements: TC-886"""
    _registry(tmp_path, [("OI-1", "pending"), ("OI-2", "ruled")])
    # No work registry and the dial at its default: the full spine's rule.
    queue = pending.open_item_queue(tmp_path)
    assert queue["cards"] == [] and queue["uncited"] == ["OI-1"]
    assert ct.uncited_open_item_findings(tmp_path, []) != []
    _light(tmp_path)
    queue = pending.open_item_queue(tmp_path)
    assert [(r["OI-ID"], c) for r, c in queue["cards"]] == [("OI-1", [])]
    assert queue["uncited"] == []


def test_the_page_shows_a_light_spine_item_as_a_card_with_no_holds(tmp_path):
    """Implements: TC-886"""
    _registry(tmp_path, [("OI-1", "pending")])
    assert 'id="OI-1"' not in _section1(tmp_path)
    _light(tmp_path)
    section = _section1(tmp_path)
    assert '<article class="card" id="OI-1">' in section
    assert "rule OI-1" in section
    assert "Holds (queued or claimed" not in section
    assert 'role="alert"' not in section
    assert "1 pending decision(s)" in gen.render(tmp_path)


def test_the_snapshot_lists_a_light_spine_item_without_a_citer(tmp_path):
    """Implements: TC-886"""
    _registry(tmp_path, [("OI-1", "pending"), ("OI-2", "implemented")])
    _light(tmp_path)
    block = status.status_block(tmp_path)
    assert "  - **OI-1** — rule OI-1\n" in block + "\n"
    assert "(holds" not in block and "OI-2" not in block
    assert "queued or claimed work item cites" not in block
    assert "Uncited" not in block


def test_the_template_and_the_guide_describe_the_variant_as_built():
    """Implements: TC-886"""
    kit = Path(__file__).resolve().parents[1] / "project-trajectory"
    header = (kit / "registries/open-items.template.toml").read_text("utf-8")
    assert "does not yet ship a light-spine variant" not in header
    assert "`[checks] trajectory_check = false`" in header
    assert "ADOPTING.md §8" in header
    guide = (kit / "ADOPTING.md").read_text("utf-8")
    section = guide.split("## 8. The light spine", 1)[1]
    assert "[checks] trajectory_check = false" in section
    assert "`pending` -> `ruled` -> `implemented`" in section


# --- TC-887: a bootstrapped light-spine repository ----------------------------

NEED = """
[need.SN-001]
status = "Drafted"
need = \"\"\"The household can see which lights are on from one place.\"\"\"
why = \"\"\"A light left on unnoticed costs power.\"\"\"
priority = "M"
acceptance = "One view lists every light that is on."
stakeholder_refs = ["STK-001"]
source = ["README.md"]

[stakeholder.STK-001]
name = "The household"
description = \"\"\"Owns the running cost of the house.\"\"\"
party = "EXT-000"
status = "Drafted"
"""

ITEM = """
[open_item.OI-1]
title = "Which hub runs the automations"
status = "pending"
raised = "2026-12-12"
one_line = "Pick the hub: the local one, because it keeps working offline."
decision = "Which hub runs the automations."
blast_radius = "- reversal: every device is paired again."
options = "- (a) local. FOR: offline. AGAINST: upkeep."
recommendation = "(a) local: it keeps working offline."
"""


def _git(root, *args):
    proc = subprocess.run(
        [shutil.which("git"), "-C", str(root), *args],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    return proc.stdout


def _regenerate(root):
    for args in (
        ["scripts/trace.py", "--bump-ids"],
        ["scripts/derive_stage.py"],
        ["scripts/gen_okf.py"],
        ["scripts/gen_open_items.py"],
    ):
        proc = run_py(args, cwd=root)
        assert proc.returncode == 0, args + [proc.stdout + proc.stderr]


def _floor(root):
    """The pre-commit hook's batched floor over the staged tree, then commit."""
    _regenerate(root)
    _git(root, "add", "-A")
    steps, _one_at_a_time = hook_check_lines(root / ".githooks/pre-commit")
    proc = run_py(["scripts/check.py", "--run-steps", ",".join(steps)], cwd=root)
    return proc


def _commit(root, message):
    proc = _floor(root)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    _git(root, "-c", "core.hooksPath=/dev/null", "commit", "-qm", message)


def _set_status(root, before, after):
    path = root / OI_REL
    text = path.read_text(encoding="utf-8")
    assert text.count(before) == 1
    path.write_text(text.replace(before, after), encoding="utf-8")


@pytest.fixture
def light_repo(scaffold):
    """The documented way in: a fresh scaffold, one need, one pending item."""
    skip_without_env_gates("git")
    _git(scaffold, "init", "-q")
    pin_autocrlf(scaffold)
    _git(scaffold, "config", "user.email", "light@example.invalid")
    _git(scaffold, "config", "user.name", "light")
    _git(scaffold, "add", "-A")
    _git(scaffold, "-c", "core.hooksPath=/dev/null", "commit", "-qm", "scaffold")
    with (scaffold / "docs/requirements/stakeholder-needs.toml").open(
        "a", encoding="utf-8", newline="\n"
    ) as fh:
        fh.write(NEED)
    with (scaffold / OI_REL).open("a", encoding="utf-8", newline="\n") as fh:
        fh.write(ITEM)
    return scaffold


def test_without_the_dial_the_full_spines_rule_refuses_the_item(light_repo):
    """Implements: TC-887"""
    proc = _floor(light_repo)
    out = proc.stdout + proc.stderr
    assert proc.returncode != 0
    assert "OI-1: pending, but no queued or claimed work item cites it" in out


def test_a_light_spine_item_moves_pending_ruled_implemented(light_repo):
    """Implements: TC-887"""
    root = light_repo
    set_process_key(root, "checks", "trajectory_check", False)
    _commit(root, "SN-001 and OI-1, pending")
    page = (root / "docs/open-items.html").read_text(encoding="utf-8")
    assert '<article class="card" id="OI-1">' in page
    assert 'role="alert"' not in page

    _set_status(
        root,
        'status = "pending"\nraised = "2026-12-12"',
        'status = "ruled"\nraised = "2026-12-12"\nruled_date = "2026-12-12"\n'
        'ruling_ref = "docs/log.md"',
    )
    _commit(root, "OI-1 ruled")
    page = (root / "docs/open-items.html").read_text(encoding="utf-8")
    assert 'id="OI-1"' not in page
    # Ruled, and nothing carries the work yet: the warn-only report names it.
    report = run_py(["scripts/gen_open_items.py", "--ruled-cover"], cwd=root)
    assert report.returncode == 0
    assert "WARN - OI-1 (Which hub runs the automations)" in report.stdout

    _set_status(root, 'status = "ruled"', 'status = "implemented"')
    _commit(root, "OI-1 implemented")
    report = run_py(["scripts/gen_open_items.py", "--ruled-cover"], cwd=root)
    assert report.returncode == 0 and "WARN" not in report.stdout
    assert "0 finding(s)" in report.stdout

    # The checks the derived stage selects pass too, the work registry left at
    # its scaffolded example.
    full = run_py(["scripts/check.py"], cwd=root)
    assert full.returncode == 0, full.stdout + full.stderr


def test_the_floor_passes_with_the_work_registry_deleted(light_repo):
    """Implements: TC-887"""
    root = light_repo
    set_process_key(root, "checks", "trajectory_check", False)
    _git(root, "rm", "-rq", "docs/work")
    assert not (root / "docs/work").exists()
    _commit(root, "SN-001 and OI-1, no work registry")
    page = (root / "docs/open-items.html").read_text(encoding="utf-8")
    assert '<article class="card" id="OI-1">' in page
