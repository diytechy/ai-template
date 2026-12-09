"""The run menu's on-demand audit: its parts, its mechanical halves and its
judgement halves (WI-1030).

`audit.py` takes no part, running ruled-cover, arch and hats in that order,
or one part name, and refuses anything else naming the set. Each part's
mechanical half writes its instruments to one findings bundle; the arch and
hats parts' judgement halves launch an independent session from the enabled
route pool and file what it finds through intake, never editing the spine.

No test calls a model. The judgement halves launch through the session
service for real, onto a stand-in agent CLI (the kit's fake-agent pattern: a
route whose command template runs a small script that records the prompt it
is handed and prints a prepared answer); the empty-pool refusals are driven
for real. Each test is tagged with the case it is evidence for.
"""

import configparser
import re
import json
import subprocess
import sys
from pathlib import Path

from conftest import KIT, ROOT, SCRIPTS, hooks_on, load_script, pin_autocrlf

audit = load_script("audit")
session = audit.audit_session
intake = audit.intake
trace = load_script("trace")
wi_convert = load_script("wi_convert")
agent_common = load_script("agent_common")

PY = Path(sys.executable).as_posix()


# --- fixtures -------------------------------------------------------------------


def _write(root, rel, text):
    path = Path(root) / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def _git(root, *args):
    proc = subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    return proc.stdout


STACK = "[paths]\nsrc = src\ntests = tests\n\n[generated]\nPROJECT_STATE.html = trajectory\n"


def _repo(tmp_path, stack=STACK, git=False):
    """A repository root with a stack profile, one source module and, with
    `git`, a commit, its hooks on and its id watermark, so the intake mint
    can run there."""
    root = tmp_path / "repo"
    _write(root, "docs/stack.ini", stack)
    _write(root, "src/mod.py", '"""A module."""\n\n\ndef run():\n    return 0\n')
    _write(root, ".gitignore", "out/\n")
    (root / "docs" / "work" / "queued").mkdir(parents=True)
    _write(root, "docs/work/queued/.gitkeep", "")
    _write(
        root,
        trace.WATERMARK,
        trace.render_watermark({s: 0 for s in trace.WATERMARK_SPACES}),
    )
    if git:
        _git(root, "init", "-q")
        pin_autocrlf(root)
        hooks_on(root)
        _git(root, "config", "user.email", "t@example.com")
        _git(root, "config", "user.name", "T")
        _git(root, "config", "commit.gpgsign", "false")
        _git(root, "symbolic-ref", "HEAD", "refs/heads/main")
        _commit(root, "seed")
    return root


def _commit(root, message):
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", message)


def _bundle_steps(bundle):
    return json.loads((Path(bundle) / "bundle.json").read_text(encoding="utf-8"))[
        "steps"
    ]


def _run(root, *args, bundle=None):
    argv = list(args) + ["--root", str(root)]
    if bundle is not None:
        argv += ["--bundle", str(bundle)]
    return audit.main(argv)


# The stand-in agent: it appends the prompt it reads on standard input to the
# control directory, adds to, changes or removes a registry file when asked to
# (`touch-spine` holding `change <path>` or `remove <path>`), and prints the
# prepared answer, or "no findings"; then it stays silent for the seconds
# `stall` holds, and exits with the code `exit-code` holds, else 0.
FAKE_AGENT = r"""
import pathlib, sys, time
ctl = pathlib.Path(sys.argv[sys.argv.index("--control") + 1])
prompt = sys.stdin.buffer.read().decode("utf-8").replace("\r\n", "\n")
count = len(list(ctl.glob("prompt-*.txt"))) + 1
(ctl / "prompt-{}.txt".format(count)).write_bytes(prompt.encode("utf-8"))
touch = ctl / "touch-spine"
if touch.exists():
    how, rel = touch.read_text(encoding="utf-8").split(" ", 1)
    spine = pathlib.Path(rel.strip())
    if how == "remove":
        spine.unlink()
    else:
        spine.parent.mkdir(parents=True, exist_ok=True)
        with spine.open("a", encoding="utf-8") as fh:
            fh.write("\n# changed by the session\n")
answer = ctl / "answer.md"
out = answer.read_text(encoding="utf-8") if answer.exists() else "no findings\n"
sys.stdout.buffer.write(out.encode("utf-8"))
sys.stdout.buffer.flush()
stall = ctl / "stall"
if stall.exists():
    time.sleep(float(stall.read_text(encoding="utf-8")))
code = ctl / "exit-code"
sys.exit(int(code.read_text(encoding="utf-8")) if code.exists() else 0)
"""


def _agent(root, tmp_path, answer=None, tier="strong", enabled="TEST-STRONG\n"):
    """Route the repository's critiques to the stand-in agent: a registry row
    whose template runs it and an enable list naming `enabled`."""
    ctl = tmp_path / "ctl"
    ctl.mkdir(exist_ok=True)
    fake = _write(tmp_path, "fake_agent.py", FAKE_AGENT)
    template = '"{}" "{}" --control "{}" --model {{model}}'.format(
        PY, fake.as_posix(), ctl.as_posix()
    )
    _write(
        root,
        "docs/agents.toml",
        '[agent.TEST-STRONG]\nfamily = "TEST"\nmodel = "stand-in"\n'
        'version = "1"\ntier = "{}"\ncmd_template = {}\nenv = ""\n'
        'notes = "the stand-in agent"\n'.format(tier, json.dumps(template)),
    )
    if enabled is not None:
        _write(root, "docs/agents-enabled", enabled)
    if answer is not None:
        _write(ctl, "answer.md", answer)
    return ctl


def _prompts(ctl):
    return [
        p.read_text(encoding="utf-8")
        for p in sorted(
            ctl.glob("prompt-*.txt"), key=lambda p: int(p.stem.split("-")[1])
        )
    ]


def _queued(root):
    rows = agent_common.read_spec_rows(Path(root) / "docs" / "work")
    return {r["WI-ID"]: r for r in rows if r.get("Status") == "queued"}


DRAFT_AND_ITEM = """The ranking: CMP-001 first.

## Dispositions

```toml
title = "Cut the stand-in component along its two clusters"
workstream = "process"
```

Evidence: the matrix's two clusters.

```toml
title = "Decide whether the stand-in component keeps its hub"
workstream = "process"

[open_item]
one_line = "Whether the hub stays inside the component"
blast_radius = "One component"
options = "keep it; move it out"
recommendation = "keep it"
```
"""


# --- TC-749: the parts ---------------------------------------------------------------


def test_no_part_runs_every_part_in_order(tmp_path):
    """Implements: TC-749"""
    root, bundle = _repo(tmp_path), tmp_path / "bundle"
    assert _run(root, "--mechanical-only", bundle=bundle) == 0
    parts = [s["part"] for s in _bundle_steps(bundle)]
    assert list(dict.fromkeys(parts)) == ["ruled-cover", "arch", "hats"]


def test_one_part_name_runs_that_part_alone(tmp_path):
    """Implements: TC-749"""
    root = _repo(tmp_path)
    for part in ("ruled-cover", "arch", "hats"):
        bundle = tmp_path / ("bundle-" + part)
        assert _run(root, part, "--mechanical-only", bundle=bundle) == 0
        assert {s["part"] for s in _bundle_steps(bundle)} == {part}
    (step,) = _bundle_steps(tmp_path / "bundle-ruled-cover")
    assert step["name"] == "ruled-cover report" and step["exit_code"] == 0
    assert step["command"].endswith("--ruled-cover")


def test_ruled_cover_launches_no_session_with_its_judgement_halves_on(
    tmp_path, monkeypatch
):
    """Implements: TC-749"""
    root, bundle = _repo(tmp_path), tmp_path / "bundle"
    assert not (root / "docs" / "agents-enabled").exists()
    calls = []
    select = session.select_route
    monkeypatch.setattr(
        session, "select_route", lambda *a, **k: calls.append(a) or select(*a, **k)
    )
    monkeypatch.setattr(session.session_service, "call", calls.append)
    assert _run(root, "ruled-cover", bundle=bundle) == 0
    assert calls == []
    (step,) = _bundle_steps(bundle)
    assert step["name"] == "ruled-cover report" and step["exit_code"] == 0


def test_any_other_argument_is_refused_naming_the_set(tmp_path, capsys):
    """Implements: TC-749"""
    root = _repo(tmp_path)
    for args in (["smoke"], ["bogus"], ["arch", "hats"], ["hats", "hats"]):
        bundle = tmp_path / "bundle"
        assert _run(root, *args, "--mechanical-only", bundle=bundle) == 2, args
        err = capsys.readouterr().err
        assert "the parts are ruled-cover, arch, hats" in err, err
        assert not bundle.exists(), args


def test_the_run_menu_forwards_a_part_to_the_audit(tmp_path):
    """Implements: TC-749"""
    root, bundle = _repo(tmp_path), tmp_path / "bundle"
    ini = _write(
        tmp_path,
        "menu.ini",
        "[run]\naudit = python {} --root {} --bundle {} --mechanical-only\n".format(
            (SCRIPTS / "audit.py").as_posix(), root.as_posix(), bundle.as_posix()
        ),
    )
    menu = [sys.executable, str(SCRIPTS / "run_menu.py"), "--file", str(ini), "audit"]
    proc = subprocess.run(menu + ["bogus"], capture_output=True, text=True)
    assert proc.returncode == 2, proc.stdout + proc.stderr
    assert "ruled-cover, arch, hats" in proc.stderr
    proc = subprocess.run(menu + ["hats"], capture_output=True, text=True)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert {s["part"] for s in _bundle_steps(bundle)} == {"hats"}


def _ini(path):
    cp = configparser.ConfigParser(interpolation=None)
    cp.read(path, encoding="utf-8")
    return cp


def test_the_template_and_this_repository_declare_the_audit():
    """Implements: TC-749"""
    template = _ini(KIT / "stack.ini.template")
    live = _ini(ROOT / "docs" / "stack.ini")
    assert template["run"]["audit"] == "python scripts/audit.py"
    assert live["run"]["audit"] == "python project-trajectory/scripts/audit.py"
    for cp in (template, live):
        assert cp["run"]["audit.desc"].strip()
        assert cp["audit"]["tools"].strip() == ""


# --- TC-750: the arch part's mechanical half ---------------------------------------

BUILT_IN = [
    "architecture rules",
    "check A",
    "check C",
    "complexity census",
    "readability report",
    "duplicates census",
    "architecture map",
]

TOOLS = (
    "[audit]\ntools =\n"
    "    {py} -c \"print('the tool ran')\"\n"
    '    {py} -c "import sys; sys.exit(3)"\n'
    "    no-such-audit-tool-wi1030 --version\n"
    "    {py} -m no_such_audit_module_wi1030\n"
    '    {py} -c "import sys; print(sys.argv[1:])" {src} {tests}\n'
)


def test_the_arch_mechanical_half_bundles_every_instrument_and_tool(tmp_path):
    """Implements: TC-750"""
    root = _repo(tmp_path, STACK + "\n" + TOOLS, git=True)
    before = _git(root, "status", "--porcelain", "--untracked-files=all")
    assert _run(root, "arch", "--mechanical-only") == 0
    bundles = sorted((root / "out" / "audit").glob("*/bundle.json"))
    assert len(bundles) == 1
    steps = _bundle_steps(bundles[0].parent)
    assert [s["name"] for s in steps][:7] == BUILT_IN
    assert all(s["status"] == "ran" for s in steps[:7])
    declared = [(s["status"], s["exit_code"]) for s in steps[7:]]
    assert declared == [
        ("ran", 0),
        ("ran", 3),
        ("not-installed", None),
        ("not-installed", None),
        ("ran", 0),
    ]
    assert "the tool ran" in steps[7]["output"]
    assert "['src', 'tests']" in steps[11]["output"]
    text = (bundles[0].parent / "findings-bundle.md").read_text(encoding="utf-8")
    assert "declared audit tool not installed: no-such-audit-tool-wi1030" in text
    assert "MODULE MAP" in (bundles[0].parent / "arch-map.md").read_text(
        encoding="utf-8"
    )
    assert _git(root, "status", "--porcelain", "--untracked-files=all") == before


def test_a_tool_whose_probe_fails_is_not_installed_with_its_reason(tmp_path):
    """Implements: TC-750"""
    tools = '[audit]\ntools =\n    {py} -m absent_package_wi1030.tool\n    {py} -m ""\n'
    root, bundle = _repo(tmp_path, STACK + "\n" + tools), tmp_path / "bundle"
    assert _run(root, "arch", "--mechanical-only", bundle=bundle) == 0
    dotted, empty = _bundle_steps(bundle)[7:]
    assert (dotted["status"], dotted["exit_code"]) == ("not-installed", None)
    assert "No module named 'absent_package_wi1030'" in dotted["output"]
    assert (empty["status"], empty["exit_code"]) == ("not-installed", None)
    assert "ValueError" in empty["output"]


def test_with_no_declared_tool_the_built_in_instruments_run_alone(tmp_path):
    """Implements: TC-750"""
    root, bundle = _repo(tmp_path), tmp_path / "bundle"
    assert _run(root, "arch", "--mechanical-only", bundle=bundle) == 0
    assert [s["name"] for s in _bundle_steps(bundle)] == BUILT_IN
    assert audit.declared_tools(None) == []


# --- TC-751: the arch part's judgement half ----------------------------------------


def test_the_arch_judgement_launches_one_session_and_files_its_findings(tmp_path):
    """Implements: TC-751"""
    root = _repo(tmp_path, git=True)
    _write(root, "docs/requirements/open-items.toml", "")
    ctl = _agent(root, tmp_path, answer=DRAFT_AND_ITEM)
    _commit(root, "route the critiques to the stand-in")
    bundle = tmp_path / "bundle"
    assert _run(root, "arch", bundle=bundle) == 0
    (prompt,) = _prompts(ctl)
    assert str(bundle / "findings-bundle.md") in prompt
    assert "the architecture map {}".format(bundle / "arch-map.md") in prompt
    assert "docs/rubrics/architecture-decomposition.md" in prompt
    assert "A1 to A8" in prompt and "B1 to B4" in prompt
    assert "its shared rules and its architecture procedure" in prompt
    assert _skill_body() in prompt
    assert "Rank the components by what a refactor would gain" in prompt
    assert "Write nothing to the spine" in prompt
    assert "## arch / check C" in prompt
    rows = _queued(root)
    titles = sorted(r["Title"] for r in rows.values())
    assert titles == [
        "Cut the stand-in component along its two clusters",
        "Decide whether the stand-in component keeps its hub",
    ]
    (held,) = [r for r in rows.values() if r["Title"].startswith("Decide")]
    assert "OI-1" in held["Predecessors"]
    items = (root / "docs/requirements/open-items.toml").read_text(encoding="utf-8")
    assert "[open_item.OI-1]" in items and 'status = "pending"' in items
    assert (bundle / "arch-critique.md").read_text(encoding="utf-8") == DRAFT_AND_ITEM
    assert (bundle / "arch-brief.md").read_text(encoding="utf-8") == prompt
    assert "citing its anchors by id" in prompt


# --- TC-752: the hats part ------------------------------------------------------------

ROSTER = """[hat.ALWAYS]
applies_when = "always"
asks = "Who reads this, and what do they need?"
listens_for = "A reader left out."

[hat.LOOPED]
applies_when = 'tags contains "loop"'
asks = "What happens unattended?"
listens_for = "A failure that pages nobody."
"""


def _needs(count):
    rows = ['[need.SN-000]\nneed = "The example."\nstatus = "Drafted"\n']
    for i in range(1, count + 1):
        tags = ', tags = ["loop"]' if i == 1 else ""
        rows.append(
            '[need.SN-{:03d}]\nneed = "Need number {}."\nstatus = "Drafted"{}\n'.format(
                i, i, "\n" + tags[2:] if tags else ""
            )
        )
    return "\n".join(rows)


SRS = """[requirement.SR-001]
title = "The first need's requirement"
sn_refs = ["SN-001"]
requirement = "The delivered harness shall answer the first need."
status = "Drafted"
"""


def _hats_repo(tmp_path, needs=9, roster=ROSTER):
    root = _repo(tmp_path, git=True)
    if roster is not None:
        _write(root, "docs/requirements/hats.toml", roster)
    _write(root, "docs/requirements/stakeholder-needs.toml", _needs(needs))
    _write(root, "docs/requirements/system-requirements.toml", SRS)
    ctl = _agent(root, tmp_path)
    _commit(root, "needs, requirements and a roster")
    return root, ctl


def _hats(root, ctl, *args):
    for p in ctl.glob("prompt-*.txt"):
        p.unlink()
    code = _run(root, "hats", *args, bundle=root.parent / "bundle")
    return code, _prompts(ctl)


def test_the_hats_mechanical_half_writes_the_worksheet(tmp_path):
    """Implements: TC-752"""
    root, _ctl = _hats_repo(tmp_path)
    bundle = tmp_path / "mech"
    assert _run(root, "hats", "--mechanical-only", bundle=bundle) == 0
    (step,) = _bundle_steps(bundle)
    assert step["name"] == "perspectives worksheet" and step["exit_code"] == 0
    assert "SN-001" in step["output"]


def test_the_hats_judgement_batches_the_scoped_needs(tmp_path):
    """Implements: TC-752"""
    root, ctl = _hats_repo(tmp_path)
    code, prompts = _hats(root, ctl)
    assert code == 0 and len(prompts) == 3
    counts = [p.count("\n### SN-") for p in prompts]
    assert counts == [4, 4, 1]
    first = prompts[0]
    assert "batch 1 of 3" in first
    assert "SR-001 — The first need's requirement" in first
    assert "**ALWAYS** — Who reads this" in first and "**LOOPED**" in first
    assert "**LOOPED**" not in prompts[1]
    assert "### SN-001 — Need number 1." in first
    assert "(perspectives recorded: none)" in first
    assert "listens for: A reader left out." in first
    assert "does the failure it listens for stand unaddressed?" in first
    assert "its shared rules and its perspectives procedure" in first
    assert "a candidate work item for a new or amended system requirement" in first
    assert "Write nothing to the spine" in first and _skill_body() in first
    code, prompts = _hats(root, ctl, "--batch-size", "2")
    assert code == 0 and [p.count("\n### SN-") for p in prompts] == [2, 2, 2, 2, 1]


def test_the_hats_scope_is_one_need_or_a_set(tmp_path):
    """Implements: TC-752"""
    root, ctl = _hats_repo(tmp_path)
    code, prompts = _hats(root, ctl, "--needs", "SN-003")
    assert code == 0 and len(prompts) == 1
    assert "### SN-003" in prompts[0] and prompts[0].count("\n### SN-") == 1
    code, prompts = _hats(root, ctl, "--needs", "SN-005,SN-002")
    assert code == 0 and len(prompts) == 1
    assert prompts[0].index("### SN-005") < prompts[0].index("### SN-002")


def test_an_unknown_need_or_a_batch_below_one_is_refused_before_any_session(
    tmp_path, capsys
):
    """Implements: TC-752"""
    root, ctl = _hats_repo(tmp_path)
    for args in (
        ["--needs", "SN-099"],
        ["--needs", "SN-000"],
        ["--batch-size", "0"],
        ["--batch-size", "-1"],
    ):
        code, prompts = _hats(root, ctl, *args)
        assert code == 2 and prompts == [], args
        assert "refused" in capsys.readouterr().err


def test_no_roster_or_no_live_need_launches_nothing(tmp_path):
    """Implements: TC-752"""
    root, ctl = _hats_repo(tmp_path / "a", roster=None)
    assert _hats(root, ctl) == (0, [])
    root, ctl = _hats_repo(tmp_path / "b", needs=0)
    assert _hats(root, ctl) == (0, [])


def test_a_malformed_roster_is_refused(tmp_path, capsys):
    """Implements: TC-752"""
    root, ctl = _hats_repo(tmp_path, roster='[hat.BROKEN]\nasks = "only"\n')
    assert _hats(root, ctl) == (2, [])
    assert "roster cannot be read" in capsys.readouterr().err


# --- TC-753: the route pool, the spine guard and the filing ------------------------


def test_an_absent_or_empty_pool_refuses_with_no_session(tmp_path, capsys):
    """Implements: TC-753"""
    stack = STACK + "\n[agent-loop]\nmodel = opus\n"
    for enabled in (None, "", "# a comment\n\n"):
        root = _repo(tmp_path / str(len(str(enabled))), stack, git=True)
        ctl = _agent(root, root.parent, enabled=enabled)
        _commit(root, "a pool")
        route, why = session.select_route(root)
        assert route is None and "docs/agents-enabled names no route" in why
        assert "docs/agents.toml to docs/agents-enabled" in why
        assert _run(root, "arch", bundle=root.parent / "bundle") == 2
        err = capsys.readouterr().err
        assert "enabled route pool is empty" in err
        assert "docs/agents-enabled names no route" in err, err
        assert _prompts(ctl) == []


def test_an_unknown_or_ineligible_route_refuses(tmp_path):
    """Implements: TC-753"""
    root = _repo(tmp_path, git=True)
    _agent(root, tmp_path, enabled="NO-SUCH-ROUTE\n")
    route, why = session.select_route(root)
    assert route is None and "NO-SUCH-ROUTE" in why
    _agent(root, tmp_path, tier="medium")
    route, why = session.select_route(root)
    assert route is None and "tier strong" in why
    route, why = session.select_route(root, "TEST-STRONG")
    assert why is None and route.entry == "TEST-STRONG"
    route, why = session.select_route(root, "OTHER-ROUTE")
    assert route is None


def test_a_session_that_changes_the_spine_is_refused_and_files_nothing(tmp_path):
    """Implements: TC-753"""
    root = _repo(tmp_path, git=True)
    _write(root, "docs/requirements/open-items.toml", "")
    _write(root, "docs/test/test-cases.toml", "")
    ctl = _agent(root, tmp_path, answer=DRAFT_AND_ITEM)
    _commit(root, "route the critiques to the stand-in")
    route, _why = session.select_route(root)
    for touch in (
        "change docs/test/test-cases.toml",
        "change docs/requirements/added.toml",
        "remove docs/requirements/open-items.toml",
        "change docs/runtime-flows.md",
    ):
        _write(ctl, "touch-spine", touch)
        result = session.critique(root, route, "judge", "audit:test")
        assert result.code == session.FAILED, touch
        assert touch.split(" ", 1)[1] in result.refusal, touch
        _git(root, "checkout", "-q", "--", ".")
        _git(root, "clean", "-qfd", "docs")
    _write(root, "docs/requirements/hats.toml", ROSTER)
    _write(root, "docs/requirements/stakeholder-needs.toml", _needs(1))
    _commit(root, "one need and a roster")
    assert _run(root, "hats", bundle=tmp_path / "bundle") == 1
    assert _queued(root) == {}


ARCHITECTURE = (
    "docs/requirements/components.toml",
    "docs/requirements/interfaces.toml",
)


def test_a_session_that_changes_an_architecture_registry_is_refused(tmp_path, capsys):
    """Implements: TC-753"""
    root = _repo(tmp_path, git=True)
    for rel in ARCHITECTURE + ("docs/requirements/open-items.toml",):
        _write(root, rel, "")
    ctl = _agent(root, tmp_path, answer=DRAFT_AND_ITEM)
    _commit(root, "the architecture registries and a route to the stand-in")
    head = _git(root, "rev-parse", "HEAD")
    for rel in ARCHITECTURE:
        _write(ctl, "touch-spine", "change " + rel)
        bundle = tmp_path / ("bundle-" + Path(rel).stem)
        assert _run(root, "arch", bundle=bundle) == 1, rel
        err = capsys.readouterr().err
        assert "arch judgement refused: the session changed {}:".format(rel) in err
        assert len(_prompts(ctl)) == 1 and _queued(root) == {}
        assert _git(root, "rev-parse", "HEAD") == head
        items = (root / "docs/requirements/open-items.toml").read_text("utf-8")
        assert items == ""
        _git(root, "checkout", "-q", "--", rel)
        for p in ctl.glob("prompt-*.txt"):
            p.unlink()


def test_valid_findings_mint_work_items_and_an_open_item(tmp_path):
    """Implements: TC-753"""
    root = _repo(tmp_path, git=True)
    _write(root, "docs/requirements/open-items.toml", "")
    _commit(root, "an open-items registry")
    minted, why = intake.file_audit_findings(root, DRAFT_AND_ITEM, "critique.md")
    assert why is None and len(minted) == 2
    rows = _queued(root)
    held = [r for r in rows.values() if r["Title"].startswith("Decide")]
    assert held and "OI-1" in held[0]["Predecessors"]
    items = (root / "docs/requirements/open-items.toml").read_text(encoding="utf-8")
    assert "[open_item.OI-1]" in items and 'status = "pending"' in items
    marks = trace.read_watermark(root)
    assert marks["WI"] >= 2 and marks["OI"] == 1
    again, why = intake.file_audit_findings(root, DRAFT_AND_ITEM, "critique.md")
    assert why is None and again == []


def test_a_malformed_block_files_nothing(tmp_path):
    """Implements: TC-753"""
    root = _repo(tmp_path, git=True)
    head = _git(root, "rev-parse", "HEAD")
    text = DRAFT_AND_ITEM + '\n```toml\ntitel = "a typo"\n```\n'
    minted, why = intake.file_audit_findings(root, text, "critique.md")
    assert minted == [] and "unknown key" in why
    assert _queued(root) == {} and _git(root, "rev-parse", "HEAD") == head
    assert intake.file_audit_findings(root, "no findings\n", "critique.md") == (
        [],
        None,
    )
    ctl = _agent(root, tmp_path, answer=text)
    _write(root, "docs/requirements/hats.toml", ROSTER)
    _write(root, "docs/requirements/stakeholder-needs.toml", _needs(1))
    _commit(root, "a route, one need and a roster")
    assert _run(root, "hats", bundle=tmp_path / "bundle") == 1
    assert len(_prompts(ctl)) == 1 and _queued(root) == {}


CUT = "\n... (cut; read the whole file)"


def test_a_bundle_past_twenty_thousand_characters_is_cut_and_named_whole(tmp_path):
    """Implements: TC-751"""
    bundle = tmp_path / "bundle"
    head = "# The bundle\n\n"
    at = head + "x" * (20_000 - len(head) - len("TAIL")) + "TAIL"
    assert len(at) == 20_000
    _write(bundle, "findings-bundle.md", at)
    whole, _why = session.arch_brief(tmp_path, bundle)
    assert whole.endswith("\n\n" + at) and CUT not in whole
    assert str(bundle / "findings-bundle.md") in whole
    _write(bundle, "findings-bundle.md", at + "Z")
    cut, _why = session.arch_brief(tmp_path, bundle)
    assert cut.endswith("\n\n" + at + CUT) and at + "Z" not in cut
    assert str(bundle / "findings-bundle.md") in cut


def test_a_batch_of_one_and_a_named_route(tmp_path):
    """Implements: TC-752, TC-753"""
    root, ctl = _hats_repo(tmp_path)
    code, prompts = _hats(root, ctl, "--needs", "SN-002,SN-001", "--batch-size", "1")
    assert code == 0 and len(prompts) == 2
    assert "### SN-002 — Need number 2." in prompts[0]
    assert "### SN-001 — Need number 1." in prompts[1]
    _agent(root, tmp_path, tier="medium")
    assert _hats(root, ctl, "--needs", "SN-001") == (2, [])
    code, prompts = _hats(root, ctl, "--needs", "SN-001", "--route", "TEST-STRONG")
    assert code == 0 and len(prompts) == 1


def test_a_malformed_or_unreadable_enable_list_refuses(tmp_path):
    """Implements: TC-753"""
    root = _repo(tmp_path)
    _agent(root, tmp_path, enabled="TEST-STRONG BUILD=many\n")
    route, why = session.select_route(root)
    assert route is None and "docs/agents-enabled" in why
    (root / "docs" / "agents-enabled").unlink()
    (root / "docs" / "agents-enabled").mkdir()
    route, why = session.select_route(root)
    assert route is None and "cannot be read" in why


def test_each_pool_refusal_stops_a_part_run_before_any_session(tmp_path, capsys):
    """Implements: TC-753"""
    root, ctl = _hats_repo(tmp_path)
    enabled = root / "docs" / "agents-enabled"
    agents = root / "docs" / "agents.toml"
    strong = agents.read_text(encoding="utf-8")
    other = strong.replace("[agent.TEST-STRONG]", "[agent.TEST-OTHER]")

    def unreadable():
        enabled.unlink()
        enabled.mkdir()

    cases = [
        (unreadable, [], "agents-enabled exists but cannot be read"),
        (
            lambda: _write(root, "docs/agents-enabled", "TEST-STRONG BUILD=many\n"),
            [],
            "docs/agents-enabled: 'TEST-STRONG BUILD=many'",
        ),
        (
            lambda: _write(root, "docs/agents-enabled", "NO-SUCH-ROUTE\nTEST-STRONG\n"),
            [],
            "'NO-SUCH-ROUTE' is not a row in docs/agents.toml",
        ),
        (
            lambda: _agent(root, tmp_path, tier="medium"),
            [],
            "no enabled model available at tier strong or stronger",
        ),
        (
            lambda: _write(root, "docs/agents.toml", strong + "\n" + other),
            ["--route", "TEST-OTHER"],
            "TEST-OTHER is not named on docs/agents-enabled",
        ),
        (
            lambda: None,
            ["--route", "OTHER-ROUTE"],
            "'OTHER-ROUTE' is not a row in docs/agents.toml",
        ),
    ]
    for arrange, route, cause in cases:
        if enabled.is_dir():
            enabled.rmdir()
        _write(root, "docs/agents.toml", strong)
        _write(root, "docs/agents-enabled", "TEST-STRONG\n")
        arrange()
        capsys.readouterr()
        assert _hats(root, ctl, "--needs", "SN-001", *route) == (2, []), cause
        err = capsys.readouterr().err
        assert "audit: refused: hats judgement: " in err and cause in err, err


def test_the_mint_raises_the_watermark_in_its_own_commit(tmp_path):
    """Implements: TC-753"""
    root = _repo(tmp_path, git=True)
    _write(root, "docs/requirements/open-items.toml", "")
    _commit(root, "an open-items registry")
    minted, why = intake.file_audit_findings(root, DRAFT_AND_ITEM, "critique.md")
    assert why is None and len(minted) == 2
    changed = _git(root, "show", "--name-only", "--format=", "HEAD").split()
    assert "docs/id-watermark" in changed
    assert "docs/requirements/open-items.toml" in changed
    assert all(rel in changed for _wi, rel in minted)


# --- TC-753: a session that does not complete ------------------------------------

# An error the agent reports: the closing result line its CLI prints.
ERROR_RESULT = '{"type": "result", "is_error": true, "result": "the model failed"}\n'


def _guarded(tmp_path):
    """A committed repository with an empty open-items registry, one need and
    a roster, its critiques routed to the stand-in, so either half can run."""
    root, ctl = _hats_repo(tmp_path, needs=1)
    _write(root, "docs/requirements/open-items.toml", "")
    _commit(root, "an open-items registry")
    return root, ctl


def _not_completed(root, ctl, capsys, part, cause, bundle):
    """Run `part` on the stand-in and assert its one session is refused: exit
    1, the refusal naming `cause` on standard error, the brief in the bundle
    and nothing filed. Returns the output written beside the brief."""
    head = _git(root, "rev-parse", "HEAD")
    for p in ctl.glob("prompt-*.txt"):
        p.unlink()
    capsys.readouterr()
    assert _run(root, part, bundle=bundle) == 1, cause
    err = capsys.readouterr().err
    assert "audit: {} judgement refused: {}".format(part, cause) in err, err
    stem = "arch" if part == "arch" else "hats-batch-1"
    (prompt,) = _prompts(ctl)
    assert (bundle / (stem + "-brief.md")).read_text(encoding="utf-8") == prompt
    assert _queued(root) == {} and _git(root, "rev-parse", "HEAD") == head
    items = (root / "docs/requirements/open-items.toml").read_text(encoding="utf-8")
    assert items == ""
    return (bundle / (stem + "-critique.md")).read_text(encoding="utf-8")


def test_a_session_that_exits_nonzero_is_refused_and_files_nothing(tmp_path, capsys):
    """Implements: TC-753"""
    root, ctl = _guarded(tmp_path)
    _write(ctl, "answer.md", DRAFT_AND_ITEM)
    _write(ctl, "exit-code", "3")
    cause = "the session failed (exit 3)"
    out = _not_completed(root, ctl, capsys, "arch", cause, tmp_path / "bundle")
    assert out == DRAFT_AND_ITEM


def test_a_session_that_times_out_is_refused_and_files_nothing(
    tmp_path, capsys, monkeypatch
):
    """Implements: TC-753"""
    monkeypatch.setattr(session, "IDLE_TIMEOUT", 5)
    root, ctl = _guarded(tmp_path)
    _write(ctl, "answer.md", DRAFT_AND_ITEM)
    _write(ctl, "stall", "120")
    cause = "the session failed (exit -1, timed out)"
    out = _not_completed(root, ctl, capsys, "hats", cause, tmp_path / "bundle")
    assert out.startswith(DRAFT_AND_ITEM) and "idle-timed out" in out


def test_a_session_that_reports_an_error_is_refused_and_files_nothing(tmp_path, capsys):
    """Implements: TC-753"""
    root, ctl = _guarded(tmp_path)
    _write(ctl, "answer.md", DRAFT_AND_ITEM + ERROR_RESULT)
    cause = "the session failed (exit 0)"
    out = _not_completed(root, ctl, capsys, "arch", cause, tmp_path / "bundle")
    assert out == DRAFT_AND_ITEM + ERROR_RESULT


def test_a_session_that_returns_no_answer_is_refused_and_files_nothing(
    tmp_path, capsys
):
    """Implements: TC-753"""
    root, ctl = _guarded(tmp_path)
    for part in ("arch", "hats"):
        for answer in ("", " \n\t \n"):
            _write(ctl, "answer.md", answer)
            bundle = tmp_path / "bundle-{}-{}".format(part, len(answer))
            cause = "the session returned no answer"
            out = _not_completed(root, ctl, capsys, part, cause, bundle)
            assert out == answer, (part, answer)
    text = "The components hold together; nothing to file.\n"
    _write(ctl, "answer.md", text)
    bundle = tmp_path / "bundle-text"
    capsys.readouterr()
    assert _run(root, "arch", bundle=bundle) == 0
    assert "audit: arch arch filed nothing" in capsys.readouterr().out
    assert (bundle / "arch-critique.md").read_text(encoding="utf-8") == text
    assert _queued(root) == {}


# --- TC-754: the critique skill ----------------------------------------------------

SKILL = KIT / "skills" / "audit-critique" / "SKILL.md"
RUBRIC = KIT / "rubrics" / "architecture-decomposition.template.md"


def test_the_skill_states_both_procedures_and_cites_the_rubric():
    """Implements: TC-754"""
    text = SKILL.read_text(encoding="utf-8")
    assert "**Shared rules.**" in text
    assert "**The architecture procedure (arch).**" in text
    assert "**The perspectives procedure (hats).**" in text
    assert "findings bundle" in text
    assert "A step whose exit code is not 0 is evidence, not a crash" in text
    assert "`not-installed` did not run" in text
    assert "a decomposition candidate is a question for you, never a verdict" in text
    (rule,) = [
        line
        for line in text.splitlines()
        if line.startswith("2. **Write nothing to the spine.**")
    ]
    assert (
        "the requirement, architecture, open-items and test-case registries, "
        "and the authored runtime flows" in rule
    )
    for path in session.SPINE_PATHS:
        assert "`" + path in rule, path
    assert "## Dispositions" in text and "```toml" in text
    assert "`[open_item]`" in text and "only the operator can decide" in text
    assert "`docs/rubrics/architecture-decomposition.md`" in text
    assert "A1 to A8" in text and "B1 to B4" in text
    assert "a candidate cut argued under A7" in text
    assert "Rank the components by what a refactor would gain" in text
    assert "listens for stand unaddressed" in text
    assert "naming the perspective" in text
    # Cited, never restated: no anchor's own statement appears in the skill.
    anchors = re.findall(
        r"^\*\*([AB]\d) — ([^*]+)\*\*", RUBRIC.read_text("utf-8"), re.M
    )
    assert len(anchors) == 12, anchors
    flat = " ".join(text.split()).casefold()
    for anchor_id, statement in anchors:
        said = " ".join(statement.split()).rstrip(".").casefold()
        assert said not in flat, anchor_id


def test_the_skill_is_indexed_and_its_copies_are_the_kits():
    """Implements: TC-754"""
    index = (KIT / "skills" / "INDEX.csv").read_text(encoding="utf-8")
    assert "\naudit-critique,kit," in index
    for agent in (".claude", ".agents"):
        copy = ROOT / agent / "skills" / "audit-critique" / "SKILL.md"
        assert copy.read_bytes() == SKILL.read_bytes(), agent
    gen = [sys.executable, str(SCRIPTS / "gen_skills_index.py")]
    proc = subprocess.run(
        gen + ["--skills", str(KIT / "skills"), "--check"],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    proc = subprocess.run(
        gen + ["--check-agents", "--root", str(ROOT)],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr


# --- one home for the critique rules: the skill (review round 1) -------------------

RULES = (
    "Write nothing to the spine",
    "File every finding as a block",
    "Rank the components by what a refactor would gain",
    "stand unaddressed",
    "```toml",
)


def _skill_body():
    """The skill's text below its frontmatter."""
    return SKILL.read_text(encoding="utf-8").split("\n---\n", 1)[1].strip("\n")


def test_each_brief_carries_the_skill_verbatim_and_no_second_copy(tmp_path):
    """Implements: TC-751, TC-752"""
    body = _skill_body()
    bundle = tmp_path / "bundle"
    _write(bundle, "findings-bundle.md", "# The bundle\n")
    arch, why = session.arch_brief(tmp_path, bundle)
    assert why is None
    root, _ctl = _hats_repo(tmp_path / "hats")
    briefs, _note, why = session.hats_briefs(root, "SN-001,SN-002", 1)
    assert why is None and len(briefs) == 2
    for brief in [arch] + [b for _label, b in briefs]:
        assert brief.count(body) == 1
        for rule in RULES:
            assert brief.count(rule) == body.count(rule) >= 1, rule
    source = Path(session.__file__).read_text(encoding="utf-8")
    for rule in RULES:
        assert rule not in source, rule


def test_a_brief_reads_an_agent_copy_and_refuses_with_no_skill(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-751, TC-752"""
    monkeypatch.setattr(session, "KIT_SKILL", tmp_path / "absent" / "SKILL.md")
    root, ctl = _hats_repo(tmp_path)
    bundle = tmp_path / "bundle"
    _write(bundle, "findings-bundle.md", "# The bundle\n")
    brief, why = session.arch_brief(root, bundle)
    assert brief is None and "audit-critique" in why and ".claude/skills" in why
    tried = [session.KIT_SKILL] + [
        root / d / "audit-critique" / "SKILL.md" for d in AGENT_ORDER
    ]
    for copy in tried:
        assert copy.as_posix() in why, copy
    assert _hats(root, ctl, "--needs", "SN-001") == (2, [])
    capsys.readouterr()
    assert _run(root, "arch", bundle=tmp_path / "arch-bundle") == 2
    err = capsys.readouterr().err
    assert "arch judgement: the audit-critique skill cannot be read" in err
    assert _prompts(ctl) == []
    assert not (tmp_path / "arch-bundle" / "arch-brief.md").exists()
    _write(root, ".agents/skills/audit-critique/SKILL.md", SKILL.read_text("utf-8"))
    brief, why = session.arch_brief(root, bundle)
    assert why is None and _skill_body() in brief
    code, prompts = _hats(root, ctl, "--needs", "SN-001")
    assert code == 0 and len(prompts) == 1 and _skill_body() in prompts[0]


# --- TC-751: the order the skill's copies are read in ------------------------------

# The agent skill folders, in the order their copies are read after the kit's.
AGENT_ORDER = (".claude/skills", ".agents/skills", ".gemini/skills")


def _copies(root, folders):
    """A copy of the skill in each of `folders`, each naming its folder."""
    for folder in folders:
        _write(
            root,
            folder + "/audit-critique/SKILL.md",
            SKILL.read_text("utf-8") + "\nThis copy is the one in {}.\n".format(folder),
        )


def _carried(root, bundle):
    """The folders whose copy the architecture brief carries."""
    brief, why = session.arch_brief(root, bundle)
    assert why is None, why
    return [f for f in AGENT_ORDER if "This copy is the one in {}.".format(f) in brief]


def test_with_the_kit_copy_present_no_agent_copy_is_carried(tmp_path, monkeypatch):
    """Implements: TC-751"""
    kit = _write(
        tmp_path,
        "kit/skills/audit-critique/SKILL.md",
        SKILL.read_text("utf-8") + "\nThis copy is the kit's.\n",
    )
    monkeypatch.setattr(session, "KIT_SKILL", kit)
    root, bundle = tmp_path / "repo", tmp_path / "bundle"
    _write(bundle, "findings-bundle.md", "# The bundle\n")
    _copies(root, AGENT_ORDER)
    assert _carried(root, bundle) == []
    brief, _why = session.arch_brief(root, bundle)
    assert brief.count("This copy is the kit's.") == 1


def test_with_no_kit_copy_the_first_agent_copy_in_the_fixed_order_is_carried(
    tmp_path, monkeypatch
):
    """Implements: TC-751"""
    monkeypatch.setattr(session, "KIT_SKILL", tmp_path / "absent" / "SKILL.md")
    root, bundle = tmp_path / "repo", tmp_path / "bundle"
    _write(bundle, "findings-bundle.md", "# The bundle\n")
    _copies(root, AGENT_ORDER)
    assert _carried(root, bundle) == [".claude/skills"]


def test_past_an_absent_or_unreadable_agent_copy_the_next_is_carried(
    tmp_path, monkeypatch
):
    """Implements: TC-751"""
    monkeypatch.setattr(session, "KIT_SKILL", tmp_path / "absent" / "SKILL.md")
    root, bundle = tmp_path / "repo", tmp_path / "bundle"
    _write(bundle, "findings-bundle.md", "# The bundle\n")
    _copies(root, AGENT_ORDER[1:])
    assert _carried(root, bundle) == [".agents/skills"]
    claude = root / AGENT_ORDER[0] / "audit-critique" / "SKILL.md"
    claude.parent.mkdir(parents=True)
    claude.write_bytes(b"\xff\xfe not UTF-8 \xff\n")
    assert _carried(root, bundle) == [".agents/skills"]
    claude.unlink()
    claude.mkdir()
    assert _carried(root, bundle) == [".agents/skills"]
    (root / AGENT_ORDER[1] / "audit-critique" / "SKILL.md").unlink()
    assert _carried(root, bundle) == [".gemini/skills"]
