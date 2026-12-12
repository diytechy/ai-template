"""`[spine] depth`: a repository can switch the implementation layer off
(WI-1016, slice (a)).

The setting's one reader (`kitlib.config.spine_depth`) and what reads it in
slice (a): the stage derivation (`spine_rules.load_spine` / `spine_stage`,
`derive_stage`, the stage fingerprint), the orphan rules
(`coherence.spine_orphan_findings` through `trace.py`), back-link coverage
(`gen_arch_map.backlink_report`) and the guarded entry points
(`agent_policy.config_conflicts`). Every case also pins that `"full"`, the
default, changes nothing: the full-spine reading here is the reading before
the setting existed.

Implements: TC-762, TC-763, TC-764, TC-765, TC-766, TC-767
"""

import subprocess
import sys

import pytest
from conftest import ROOT, load_script, pin_autocrlf

RULES = load_script("spine_rules")
DS = load_script("derive_stage")
CHECK = load_script("check")
COHERENCE = load_script("coherence")
POLICY = load_script("agent_policy")
ARCH_MAP = load_script("gen_arch_map")
TRACE = ROOT / "project-trajectory" / "scripts" / "trace.py"
from kitlib import authority as kauthority  # noqa: E402
from kitlib import config as kconfig  # noqa: E402
from kitlib import ladder as kladder  # noqa: E402
from kitlib import spine as kspine  # noqa: E402
from kitlib import stage as kstage  # noqa: E402


def write_process(root, body):
    """`<root>/docs/process.toml` holding `body`, LF line endings."""
    docs = root / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    with (docs / "process.toml").open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(body)


def _depth(value):
    """A `[spine]` table declaring `depth = value`, the key on line 3."""
    return "\n[spine]\ndepth = {}\n".format(value)


# --- the one reader (TC-762) -------------------------------------------------


@pytest.mark.parametrize(
    "body, depth, refused",
    [
        pytest.param(None, "full", False, id="no-file"),
        pytest.param("", "full", False, id="empty-file"),
        pytest.param("\n[spine]\n", "full", False, id="no-key"),
        pytest.param(_depth('"full"'), "full", False, id="full"),
        pytest.param(_depth('"requirements"'), "requirements", False, id="off"),
        pytest.param(_depth('" Requirements "'), "requirements", False, id="case"),
        pytest.param(_depth('"llr-off"'), "full", True, id="unknown-word"),
        pytest.param(_depth("false"), "full", True, id="bool"),
        pytest.param(_depth("1"), "full", True, id="int"),
        pytest.param('spine = "requirements"\n', "full", True, id="not-a-table"),
        pytest.param("[spine\n", "full", True, id="unparseable"),
    ],
)
def test_the_depth_reads_full_unless_declared_and_refuses_each_bad_value(
    tmp_path, body, depth, refused
):
    """An absent file, table or key reads `"full"`; the two declared words read
    themselves, trimmed and lowercased as `config_conflicts` compares them;
    anything else reads `"full"`, so no gate turns off, and is refused by name.

    Implements: TC-762"""
    if body is not None:
        write_process(tmp_path, body)
    got, refusal = kconfig.spine_depth(tmp_path)
    assert got == depth
    assert bool(refusal) is refused, refusal
    if refused:
        assert "docs/process.toml" in refusal
        assert "full" in refusal and "requirements" in refusal
    if refused and body.startswith("\n[spine]"):
        assert "docs/process.toml:3" in refusal and "depth" in refusal


def test_the_guarded_entry_points_refuse_a_depth_outside_the_set(tmp_path):
    """`config_conflicts` types the key and closes it on the reader's set.

    Implements: TC-762"""
    docs = tmp_path / "docs"
    write_process(tmp_path, _depth('"requirements"'))
    assert POLICY.config_conflicts(docs) == []
    write_process(tmp_path, _depth('"none"'))
    found = POLICY.config_conflicts(docs)
    assert len(found) == 1 and "[spine] depth" in found[0], found
    write_process(tmp_path, _depth("true"))
    assert any("depth" in line for line in POLICY.config_conflicts(docs))
    # A `spine` that is not a table is refused by name too, not passed.
    write_process(tmp_path, 'spine = "requirements"\n')
    found = POLICY.config_conflicts(docs)
    assert len(found) == 1 and "`spine`" in found[0] and "table" in found[0], found
    # Normalization is one rule: the validator's word is the reader's.
    assert POLICY.mode_word is kconfig.mode_word


def test_the_template_and_this_repository_declare_the_full_spine():
    """The shipped template and the kit's own configuration hold `"full"`.

    Implements: TC-762"""
    assert kconfig.spine_depth(ROOT) == ("full", None)
    template = (ROOT / "project-trajectory" / "process.toml.template").read_text(
        encoding="utf-8"
    )
    data = kconfig.read_toml_text(template)
    assert data["spine"]["depth"] == "full"
    assert kconfig.SPINE_DEPTHS == ("full", "requirements")


# --- the stage (TC-763) ------------------------------------------------------


def _spine(sr_method="Test"):
    """An accepted need answered by an accepted SR, a TC verifying the SR
    directly, and no design row: the full spine reads it at DevStg-LLReqs."""
    return dict(
        srs=[
            {
                "SR-ID": "SR-001",
                "SN-Refs": "SN-001",
                "VerificationMethod": sr_method,
                "Status": "Accepted",
            }
        ],
        llrs=[],
        tcs=[{"TC-ID": "TC-001", "Verifies": "SR-001", "Status": "Accepted"}],
        sn_ids={"SN-001"},
        sn_draft=set(),
    )


def test_the_tier_off_skips_the_llreqs_rung_and_the_default_keeps_it():
    """Implements: TC-763"""
    assert RULES.spine_stage(**_spine()) == kladder.STAGE_LLREQS
    assert RULES.spine_stage(**_spine(), llr_tier=True) == kladder.STAGE_LLREQS
    assert RULES.spine_stage(**_spine(), llr_tier=False) == kladder.STAGE_IMPL
    # The rungs either side are untouched: a Drafted SR still holds Reqs, a
    # missing TC still holds Tests, and a Drafted design row left in place
    # holds nothing once the tier is off (trace refuses the row instead).
    drafted = _spine()
    drafted["srs"] = [dict(drafted["srs"][0], Status="Drafted")]
    assert RULES.spine_stage(**drafted, llr_tier=False) == kladder.STAGE_REQS
    untested = dict(_spine(), tcs=[])
    assert RULES.spine_stage(**untested, llr_tier=False) == kladder.STAGE_TESTS
    left = dict(_spine(), llrs=[{"LLR-ID": "LLR-001", "Status": "Drafted"}])
    assert RULES.spine_stage(**left, llr_tier=False) == kladder.STAGE_IMPL


def _registries(root):
    """The rows of `_spine()` as TOML registries under `root/docs`."""
    req = root / "docs" / "requirements"
    req.mkdir(parents=True, exist_ok=True)
    (root / "docs" / "test").mkdir(parents=True, exist_ok=True)
    files = {
        req / "stakeholder-needs.toml": (
            '[need.SN-001]\nneed = "A user can add two numbers."\nstatus = "Accepted"\n'
        ),
        req / "system-requirements.toml": (
            '[requirement.SR-001]\ntitle = "Adds"\nsn_refs = ["SN-001"]\n'
            'requirement = "The system shall add two numbers."\n'
            'verification_method = "Test"\nstatus = "Accepted"\nphase = 1\n'
        ),
        root / "docs" / "test" / "test-cases.toml": (
            '[test.TC-001]\nverifies = ["SR-001"]\nlevel = "Unit"\n'
            'method = "Add 1 and 2."\nexpected = "3."\nautomated = "Yes"\n'
            'evidence = "tests/test_add.py::test_add"\nstatus = "Accepted"\n'
            "phase = 1\n"
        ),
    }
    for path, text in files.items():
        with path.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)


def test_the_derivation_reads_the_depth_and_the_fingerprint_moves_only_off_full(
    tmp_path,
):
    """The derivation reads whether the design tier is in force beside the
    loader's rows (the loader reads registries only), and the stage
    fingerprint folds the depth only when it is not `"full"`.

    Implements: TC-763"""
    _registries(tmp_path)
    assert "llr_tier" not in RULES.load_spine(tmp_path / "docs")
    assert RULES.llr_tier_in_force(tmp_path) is True
    assert DS.derive(tmp_path)["live-stage"] == kladder.STAGE_LLREQS
    absent = kstage.fingerprint(tmp_path, memo=None)
    write_process(tmp_path, _depth('"full"'))
    assert RULES.llr_tier_in_force(tmp_path) is True
    assert DS.derive(tmp_path)["live-stage"] == kladder.STAGE_LLREQS
    assert kstage.fingerprint(tmp_path, memo=None) == absent
    write_process(tmp_path, _depth('"requirements"'))
    assert RULES.llr_tier_in_force(tmp_path) is False
    assert DS.derive(tmp_path)["live-stage"] == kladder.STAGE_IMPL
    assert kstage.fingerprint(tmp_path, memo=None) != absent
    # A refused value reads full, here as everywhere.
    write_process(tmp_path, _depth('"nope"'))
    assert RULES.llr_tier_in_force(tmp_path) is True
    assert kstage.fingerprint(tmp_path, memo=None) == absent


def _commit_all(root):
    """`git init` `root` if needed and commit everything in it."""

    def git(*args):
        subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)

    if not (root / ".git").exists():
        git("init", "-q")
        git("config", "user.email", "t@example.com")
        git("config", "user.name", "T")
        git("config", "commit.gpgsign", "false")
        pin_autocrlf(root)
    git("add", "-A")
    git("commit", "-q", "-m", "state")


@pytest.mark.parametrize(
    "head, worktree",
    [
        pytest.param("requirements", "full", id="head-off"),
        pytest.param("full", "requirements", id="head-full"),
    ],
)
def test_a_historical_reading_takes_its_own_revision_s_depth(tmp_path, head, worktree):
    """`derive_stage._spine_at` reads the depth the revision declared, not the
    working tree's: the phase rule's before side is the stage HEAD stood at.

    Implements: TC-763"""
    _registries(tmp_path)
    write_process(tmp_path, _depth('"{}"'.format(head)))
    at_head = DS.derive(tmp_path)["stage"]
    _commit_all(tmp_path)
    write_process(tmp_path, _depth('"{}"'.format(worktree)))
    assert DS.derive(tmp_path)["stage"] != at_head
    before = DS._spine_at(tmp_path, "HEAD")
    assert before["llr_tier"] is (head == "full")
    assert DS._effective(before) == at_head


def test_a_removed_rung_compares_by_its_place_in_the_unchanged_ladder():
    """A rung the depth removes is never the stage, so a value naming it is
    read by its place: the operator dial holds through the nearest present
    rung below it, and a `from-stage` starts at the next present rung above.

    Implements: TC-766"""
    order = kladder.STAGE_ORDER
    assert order.index(kladder.STAGE_ARCH) + 1 == order.index(kladder.STAGE_LLREQS)
    present = [r for r in order if r != kladder.STAGE_LLREQS]
    profile = kconfig.parse_stack_ini(
        "[step:removed]\nfrom-stage = {}\n[step:tests]\nfrom-stage = {}\n".format(
            kladder.STAGE_LLREQS, kladder.STAGE_TESTS
        )
    )
    removed = kconfig.step_threshold(profile, "step:removed")
    from_tests = kconfig.step_threshold(profile, "step:tests")
    assert (removed, from_tests) == (kladder.STAGE_LLREQS, kladder.STAGE_TESTS)
    for stage in present:
        # The dial naming the removed rung holds exactly what Arch holds.
        assert kauthority.holds_under(kladder.STAGE_LLREQS, stage) == (
            kauthority.holds_under(kladder.STAGE_ARCH, stage)
        ), stage
        # A step from the removed rung runs exactly where one from Tests does,
        # read through the from-stage reader and the one comparison.
        runs = CHECK.at_or_above(stage, removed)
        assert runs == CHECK.at_or_above(stage, from_tests), stage


# --- the orphan rules (TC-764) -----------------------------------------------


def _orphans(llr_tier=None, llrs=()):
    spine = _spine()
    kwargs = {} if llr_tier is None else {"llr_tier": llr_tier}
    findings, _ids = COHERENCE.spine_orphan_findings(
        spine["srs"],
        list(llrs),
        spine["tcs"],
        [],
        {"SR-001"},
        {r["LLR-ID"] for r in llrs},
        spine["sn_ids"],
        spine["sn_draft"],
        **kwargs,
    )
    return findings


def test_the_tier_off_drops_only_the_no_design_row_finding():
    """Implements: TC-764"""
    assert _orphans() == _orphans(llr_tier=True)
    assert any("has no LLR" in f for f in _orphans())
    assert _orphans(llr_tier=False) == []
    # The SR's other rules still hold with the tier off.
    spine = _spine()
    findings, _ids = COHERENCE.spine_orphan_findings(
        spine["srs"],
        [],
        [],
        [],
        {"SR-001"},
        set(),
        {"SN-001"},
        set(),
        llr_tier=False,
    )
    assert findings == ["SR SR-001 has no test (TC)"]


def test_a_design_row_left_in_place_is_named_in_the_carrier_it_sits_in():
    """The design-rows-present finding names the registry file the loader
    resolved, the legacy CSV carrier included, and the TOML one by default.

    Implements: TC-764"""
    rows = [{"LLR-ID": "LLR-001"}]
    req = ROOT / "docs" / "requirements"
    for carrier, name in [
        (None, "low-level-requirements.toml"),
        (req / "low-level-requirements.csv", "low-level-requirements.csv"),
    ]:
        (line,) = COHERENCE.design_rows_off_findings(
            rows, "requirements", None, carrier
        )
        assert line.startswith("docs/requirements/{} LLR-001 ".format(name)), line
    assert COHERENCE.design_rows_off_findings(rows, "full", None, None) == []


def _trace(root):
    proc = subprocess.run(
        [sys.executable, str(TRACE), "--strict", "--root", str(root)],
        capture_output=True,
        encoding="utf-8",
    )
    return proc.returncode, proc.stdout + proc.stderr


def _traced_tree(root):
    _registries(root)
    proc = subprocess.run(
        [sys.executable, str(TRACE), "--bump-ids", "--root", str(root)],
        capture_output=True,
        encoding="utf-8",
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_trace_judges_the_spine_at_its_declared_depth(tmp_path):
    """Full (absent or declared) orphans an SR with no design row; the tier off
    traces SR to TC alone; a design row left under the tier off, and a depth
    outside the set, are each refused by name.

    Implements: TC-764"""
    _traced_tree(tmp_path)
    code, out = _trace(tmp_path)
    assert code == 1 and "SR SR-001 has no LLR" in out, out
    write_process(tmp_path, _depth('"full"'))
    assert _trace(tmp_path) == (code, out)
    write_process(tmp_path, _depth('"requirements"'))
    code, out = _trace(tmp_path)
    assert code == 0, out
    llrs = tmp_path / "docs" / "requirements" / "low-level-requirements.toml"
    with llrs.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(
            '[design.LLR-001]\nsr_refs = ["SR-001"]\ntitle = "t"\n'
            'detail = "d"\nstatus = "Drafted"\nphase = 1\n'
        )
    code, out = _trace(tmp_path)
    assert code == 1, out
    assert "LLR-001" in out and "[spine] depth" in out, out
    llrs.unlink()
    write_process(tmp_path, _depth('"partial"'))
    code, out = _trace(tmp_path)
    assert code == 1 and "docs/process.toml:3" in out, out
    # The refused value reads full, so the orphan rule is back on too.
    assert "SR SR-001 has no LLR" in out, out


# --- back-link coverage and the review set (TC-765, TC-767) -------------------


def test_backlink_coverage_measures_sr_rows_with_the_tier_off(tmp_path):
    """Implements: TC-765"""
    _registries(tmp_path)
    req = tmp_path / "docs" / "requirements" / "system-requirements.toml"
    with req.open("a", encoding="utf-8", newline="\n") as fh:
        fh.write(
            '\n[requirement.SR-002]\ntitle = "Inspected"\nsn_refs = ["SN-001"]\n'
            'requirement = "r"\nverification_method = "Inspection"\n'
            'status = "Accepted"\nphase = 1\n'
            '\n[requirement.SR-003]\ntitle = "Drafted"\nsn_refs = ["SN-001"]\n'
            'requirement = "r"\nverification_method = "Test"\n'
            'status = "Drafted"\n'
        )
    src = tmp_path / "src"
    src.mkdir()
    (src / "add.py").write_text('"""Implements: SR-001"""\n', encoding="utf-8")
    lines, ok = ARCH_MAP.backlink_report([src], tmp_path)
    assert ok and "no live LLR rows" in lines[0], lines
    write_process(tmp_path, _depth('"requirements"') + "\n[checks]\n")
    lines, ok = ARCH_MAP.backlink_report([src], tmp_path)
    assert ok and "1/1 live SR rows" in lines[0], lines
    (src / "add.py").write_text("# nothing\n", encoding="utf-8")
    write_process(
        tmp_path, _depth('"requirements"') + "\n[checks]\nbacklink_coverage_min = 50\n"
    )
    lines, ok = ARCH_MAP.backlink_report([src], tmp_path)
    assert not ok and "0/1 live SR rows" in lines[0], lines
    assert any("SR-001" in line for line in lines[1:]), lines


def test_the_review_set_reaches_an_sr_verified_directly_with_no_design_rows():
    """The review scope needs no setting: with no design rows it reaches the
    test cases verifying the SR itself and reports no design-row gap.

    Implements: TC-767"""
    tcs = [
        {
            "TC-ID": "TC-001",
            "Verifies": "SR-001",
            "Evidence": "tests/test_add.py::test_add",
        }
    ]
    tags = {"TC-001": ["tests/test_add.py::test_add"]}
    files, listed, gaps = kspine.review_scope(
        ["SR-001"], [], tcs, tags, "tests", lambda _p: True
    )
    assert files == ["tests/test_add.py"] and listed == [] and gaps == []
    _f, _l, gaps = kspine.review_scope(["SR-001"], [], [], {}, "tests", bool)
    assert gaps == ["SR-001: no test case verifies it"]
