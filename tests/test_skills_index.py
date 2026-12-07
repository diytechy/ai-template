"""gen_skills_index.py: the skills applicability index stays generated + honest.

The kit's `skills/` folder holds agent-neutral SKILL.md definitions; INDEX.csv is
a generated scan surface over their frontmatter (like the code map). These tests
pin the frontmatter contract and the generator's behavior.

Implements: TC-025
"""

import re

import pytest
from conftest import KIT, load_script

pytestmark = pytest.mark.smoke

SKILLS = KIT / "skills"


def test_kit_ships_the_skills_layer():
    assert SKILLS.is_dir(), "kit must ship a skills/ source dir"
    assert (SKILLS / "README.md").exists(), "skills/README.md (the contract) missing"
    assert (SKILLS / "INDEX.csv").exists(), "generated skills/INDEX.csv missing"
    # At least the five authored skills, each a dir with a SKILL.md.
    skill_dirs = [p for p in SKILLS.iterdir() if p.is_dir()]
    assert len(skill_dirs) >= 5
    for d in skill_dirs:
        assert (d / "SKILL.md").exists(), "missing SKILL.md in " + d.name


def test_every_skill_frontmatter_is_valid():
    gen = load_script("gen_skills_index")
    for skill_md in sorted(SKILLS.glob("*/SKILL.md")):
        fm = gen.parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        # name + description are the two agent-required fields; name == dir name.
        assert fm.get("name") == skill_md.parent.name, skill_md
        assert fm.get("description"), "missing description: " + str(skill_md)
        # scope is the kit-vs-this-repo split driver.
        assert fm.get("scope") in ("kit", "this-repo"), skill_md


def test_index_row_count_matches_skill_dirs():
    gen = load_script("gen_skills_index")
    rows = gen.collect_skills(SKILLS)
    n_dirs = len(list(SKILLS.glob("*/SKILL.md")))
    assert len(rows) == n_dirs


def test_downstream_resync_skill_points_at_the_pack_rather_than_restating_it():
    """The re-sync rules have ONE home: RESYNC_PACK.md (OI-27, ruled 2026-08-13).

    The skill used to restate ADOPTING.md §6's migration recipes — including a
    hand-maintained note that had drifted from the authority within weeks at zero
    re-sync traffic. §6's recipe half then moved into the pack, and the skill
    became a router: it names the pack and nothing else. This pin is deliberately
    shaped as "no WI-keyed content", because that is the exact form the
    duplication took and the exact form it would come back in — the entries are
    keyed by kit SHA now, so a WI id OR a `[since <sha>]` anchor reappearing here
    means someone copied an entry across instead of linking it.
    """
    text = (SKILLS / "downstream-resync" / "SKILL.md").read_text(encoding="utf-8")
    body = text.split("---", 2)[2]  # frontmatter is not prose
    assert "RESYNC_PACK.md" in body, "the skill must name its authority"
    strays = sorted(set(re.findall(r"\bWI-\d+\b", body)))
    assert not strays, (
        "the skill restates pack entry content again ({}) — the entries are "
        "keyed by WI id and kit SHA, so point at the pack instead of copying it "
        "across; the copy is what drifted last time (OI-27)".format(", ".join(strays))
    )
    anchors = sorted(set(re.findall(r"\[since [0-9a-f]{7,40}\]", body)))
    assert not anchors, (
        "the skill carries a pack ENTRY anchor ({}) — an anchored entry belongs "
        "in RESYNC_PACK.md §3/§4, never in a second home".format(", ".join(anchors))
    )


def test_generator_rejects_name_dir_mismatch(tmp_path):
    gen = load_script("gen_skills_index")
    bad = tmp_path / "skills" / "wrong-name"
    bad.mkdir(parents=True)
    (bad / "SKILL.md").write_text(
        "---\nname: different\ndescription: x\n---\nbody\n", encoding="utf-8"
    )
    try:
        gen.collect_skills(tmp_path / "skills")
        assert False, "expected a ValueError on name/dir mismatch"
    except ValueError as e:
        assert "!=" in str(e)


def test_check_refuses_a_description_under_the_floor(tmp_path, capsys, monkeypatch):
    """Implements: TC-291"""
    # The description is the only text an agent reads to decide whether to load
    # a skill, so one too short to say WHEN to use it is a skill that never
    # triggers. `--check` refuses it by name; one at the floor passes.
    gen = load_script("gen_skills_index")
    skills = tmp_path / "skills"
    for name, desc in (("terse", "Use it."), ("ample", "x" * gen.DESCRIPTION_FLOOR)):
        (skills / name).mkdir(parents=True)
        (skills / name / "SKILL.md").write_text(
            "---\nname: {}\ndescription: {}\n---\nbody\n".format(name, desc),
            encoding="utf-8",
        )
    gen_argv = ["gen_skills_index.py", "--skills", str(skills)]
    monkeypatch.setattr("sys.argv", gen_argv)
    gen.main()  # writes a fresh INDEX.csv, so staleness is not what fails next
    monkeypatch.setattr("sys.argv", gen_argv + ["--check"])
    try:
        gen.main()
        assert False, "expected --check to refuse the short description"
    except SystemExit as e:
        assert e.code == 1
    err = capsys.readouterr().err
    assert "terse" in err and "ample" not in err
    assert str(gen.DESCRIPTION_FLOOR) in err
    # One line marked SHORT per short skill, naming it, its length ("Use it."
    # is 7 characters) and the floor.
    (line,) = [ln for ln in err.splitlines() if "SHORT" in ln]
    assert "SHORT - terse:" in line
    assert " 7 characters" in line and str(gen.DESCRIPTION_FLOOR) in line


def test_the_floor_is_checked_before_the_index_is_compared(
    tmp_path, capsys, monkeypatch
):
    """Implements: TC-291"""
    # With no index written the index is stale too, yet the check refuses on
    # the floor alone: it applies the floor first and exits before comparing.
    gen = load_script("gen_skills_index")
    skills = tmp_path / "skills"
    (skills / "terse").mkdir(parents=True)
    (skills / "terse" / "SKILL.md").write_text(
        "---\nname: terse\ndescription: Use it.\n---\nbody\n", encoding="utf-8"
    )
    monkeypatch.setattr(
        "sys.argv", ["gen_skills_index.py", "--skills", str(skills), "--check"]
    )
    try:
        gen.main()
        assert False, "expected --check to refuse the short description"
    except SystemExit as e:
        assert e.code == 1
    err = capsys.readouterr().err
    assert "SHORT - terse:" in err
    assert "STALE" not in err, err


def test_every_shipped_description_clears_the_floor():
    """Implements: TC-291"""
    gen = load_script("gen_skills_index")
    rows = gen.collect_skills(SKILLS)
    assert gen.short_descriptions(rows) == []


def test_gate_advance_names_the_stage_gate_rejudge_step():
    """Implements: TC-248"""
    text = (SKILLS / "gate-advance" / "SKILL.md").read_text(encoding="utf-8")
    body = text.split("---", 2)[2]
    assert "python scripts/intake.py rejudge --checkpoint stage-gate" in body
    assert "required" in body


_RECORD_ID = re.compile(r"\b(?:WI|SN|SR|LLR|TC|IF|OI|CMP)-\d+\b")
_RUBRIC = KIT / "rubrics" / "architecture-decomposition.template.md"
_A8_TESTS = (
    "A describable state",
    "An invented number",
    "A paraphrase",
    "No pass/fail of its own",
)


def test_architecture_decomposition_skill_walks_four_steps_and_cites_the_rubric():
    """The skill is the author's procedure; the rubric is the standard. The skill
    cites the rubric's anchors by id, writes each step's result to a home the
    project already has, and restates no anchor.

    Adequacy: a skill that copied an anchor's title or one of A8's test labels
    into its body would be a second home for the rubric's text, and the first
    rubric edit would leave it stale."""
    skill_md = SKILLS / "architecture-decomposition" / "SKILL.md"
    assert skill_md.is_file(), "the kit ships no architecture-decomposition skill"
    text = skill_md.read_text(encoding="utf-8")
    fm = load_script("gen_skills_index").parse_frontmatter(text)
    assert fm.get("scope") == "kit"
    assert "planning a work item" in fm.get("description", "")
    assert "DevStg-Arch" in fm.get("description", "")
    body = text.split("---", 2)[2]
    # A8 holds two descent rules, the first of them four tests.
    for where in (fm.get("description", ""), body):
        assert "two descent rules" in where
        assert "two descent tests" not in where
    for cited in (
        "docs/rubrics/architecture-decomposition.md",
        "A2",
        "A3",
        "A4",
        "A8",
        "deep-module-design",
        "docs/runtime-flows.md",
        "docs/requirements/interfaces.toml",
    ):
        assert cited in body, cited
    rubric = " ".join(_RUBRIC.read_text(encoding="utf-8").split())
    titles = re.findall(r"\*\*A\d+ — (.+?)\.\*\*", rubric)
    assert titles, "the rubric declares no anchor heads"
    flat = " ".join(body.split())
    for title in titles + list(_A8_TESTS):
        assert title not in flat, title
    assert _RECORD_ID.findall(body) == []
    names = [
        name
        for name, _path in load_script("bootstrap").select_skills(None, None, False)
    ]
    assert "architecture-decomposition" in names


# --- WI-1025: the index check's body, moved to LLR-281 ------------------------


def _one_skill(tmp_path, description):
    skills = tmp_path / "skills"
    (skills / "one").mkdir(parents=True)
    (skills / "one" / "SKILL.md").write_text(
        "---\nname: one\ndescription: {}\n---\nbody\n".format(description),
        encoding="utf-8",
    )
    return skills


def _main(gen, monkeypatch, *argv):
    monkeypatch.setattr("sys.argv", ["gen_skills_index.py", *argv])
    try:
        gen.main()
    except SystemExit as exit_:
        return exit_.code
    return 0


def test_the_check_compares_the_index_line_endings_aside(tmp_path, monkeypatch, capsys):
    """Implements: TC-291"""
    gen = load_script("gen_skills_index")
    skills = _one_skill(tmp_path, "x" * gen.DESCRIPTION_FLOOR)
    assert _main(gen, monkeypatch, "--skills", str(skills)) == 0
    index = skills / "INDEX.csv"
    index.write_bytes(index.read_bytes().replace(b"\n", b"\r\n"))
    assert _main(gen, monkeypatch, "--skills", str(skills), "--check") == 0
    assert "index fresh" in capsys.readouterr().out


def test_a_project_with_no_skills_directory_passes_the_check_saying_so(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-291"""
    gen = load_script("gen_skills_index")
    absent = tmp_path / "skills"
    assert _main(gen, monkeypatch, "--skills", str(absent), "--check") == 0
    assert "no skills dir" in capsys.readouterr().out


def test_the_floor_is_one_hundred_characters(tmp_path, monkeypatch, capsys):
    """Implements: TC-291"""
    gen = load_script("gen_skills_index")
    short = _one_skill(tmp_path / "short", "x" * 99)
    assert _main(gen, monkeypatch, "--skills", str(short), "--check") == 1
    assert "SHORT - one:" in capsys.readouterr().err
    level = _one_skill(tmp_path / "level", "x" * 100)
    _main(gen, monkeypatch, "--skills", str(level))
    assert _main(gen, monkeypatch, "--skills", str(level), "--check") == 0


def test_a_stale_index_fails_the_check_naming_its_path_and_a_fresh_one_passes(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-291"""
    gen = load_script("gen_skills_index")
    skills = _one_skill(tmp_path, "x" * gen.DESCRIPTION_FLOOR)
    assert _main(gen, monkeypatch, "--skills", str(skills)) == 0
    capsys.readouterr()
    assert _main(gen, monkeypatch, "--skills", str(skills), "--check") == 0
    assert "index fresh" in capsys.readouterr().out
    # Every description clears the floor, so only the comparison speaks.
    skill = skills / "one" / "SKILL.md"
    skill.write_text(
        skill.read_text(encoding="utf-8").replace("x", "y"), encoding="utf-8"
    )
    assert _main(gen, monkeypatch, "--skills", str(skills), "--check") == 1
    stale = [ln for ln in capsys.readouterr().err.splitlines() if "STALE" in ln]
    assert len(stale) == 1, stale
    assert str(skills / "INDEX.csv") in stale[0], stale
