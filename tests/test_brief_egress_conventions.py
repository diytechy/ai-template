"""The push-channel egress conventions, as a standing sweep (SR-175 / LLR-176).

SR-175 (C-DPR-3, ruled at sitting-3 SS0.4 item 8, 2026-08-17): the loop's brief
composers keep a real inclusion discipline -- no commit authorship is ever
formatted into a prompt -- that until this row was held in place by nothing but
the code itself. The WI-468 intake measurement swept the prompt path for
authorship tokens and found zero hits; this module turns that one-time
measurement into a standard, so a composer that starts formatting `%an`/`%ae` into
a brief fails here rather than shipping quietly. The functional half of TC-171
(a sentinel planted in status.md/log.md never reaches the planning surface)
lives in test_plan_briefs.py.

The sweep asserts the ABSENCE CLASS, not any particular formatting: every
prompt-composing module and every shipped prompt template is scanned, so a new
template joins the checks by default without editing this file.
"""

import re
from pathlib import Path
import pytest

pytestmark = pytest.mark.smoke

REPO = Path(__file__).resolve().parents[1]
SCRIPTS = REPO / "project-trajectory" / "scripts"
PROMPTS = REPO / "project-trajectory" / "prompts"

# The modules that compose content for dispatch to an external model runner
# (LLR-176's enumerated composing path).
COMPOSING_MODULES = (
    "agent_brief.py",  # worker_prompt / critique_brief
    "component_context.py",  # the component-context block the briefs carry
    "plan_briefs.py",  # the dual-plan round's allowlist surface
    "adjudicate_brief.py",  # compose: spec + report + oneline/name-status logs
    "amendment_brief.py",  # the amendment arm: registry rows and snapshot copies
    "intake.py",  # context_block
    "prompts.py",  # the template loader/renderer
)

# Authorship egress tokens: git pretty-format authorship fields, the --author
# selector, and the two subcommands whose default output embeds authorship.
AUTHORSHIP_TOKENS = re.compile(r"%an|%ae|%ad|--author\b|git blame|git show\b")


def test_no_authorship_token_in_the_prompt_composing_path():
    """Implements: TC-171"""
    surfaces = [SCRIPTS / name for name in COMPOSING_MODULES]
    templates = sorted(PROMPTS.glob("*.md"))
    assert templates, "no shipped prompt templates found -- sweep would be vacuous"
    surfaces += templates
    hits = []
    for path in surfaces:
        assert path.exists(), "composing surface missing: {}".format(path)
        text = path.read_text(encoding="utf-8")
        for lineno, line in enumerate(text.splitlines(), 1):
            if AUTHORSHIP_TOKENS.search(line):
                hits.append(
                    "{}:{}: {}".format(path.relative_to(REPO), lineno, line.strip())
                )
    assert not hits, (
        "authorship egress token(s) in the prompt-composing path "
        "(SR-175: the brief-inclusion rule excludes commit authorship):\n"
        + "\n".join(hits)
    )


def _code_strings(path):
    """Every string constant in a module's code, docstrings left out: what the
    module can read or format, as opposed to what its prose says."""
    import ast

    tree = ast.parse(path.read_text(encoding="utf-8"))
    docs = set()
    for node in ast.walk(tree):
        body = getattr(node, "body", None)
        if isinstance(body, list) and body and isinstance(body[0], ast.Expr):
            if isinstance(getattr(body[0], "value", None), ast.Constant):
                docs.add(id(body[0].value))
    return [
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and id(node) not in docs
    ]


def test_the_activity_log_is_named_by_no_composer_of_a_judged_brief():
    """Implements: TC-171"""
    # No brief composer's code reads or names the activity log: no string any
    # prompt-composing module reads or formats names docs/log.md (their
    # docstrings may say why), so the log - a lane's narrative - cannot reach a
    # brief through a composer.
    for name in COMPOSING_MODULES:
        hits = [s for s in _code_strings(SCRIPTS / name) if "log.md" in s]
        assert not hits, (name, hits)


# The shipped templates whose notes name the activity log among what the brief
# leaves out, and the prompts that tell the session itself not to read it.
LEFT_OUT_IN_NOTES = (
    "adjudicate-amendment",
    "adjudicate-first-acceptance",
    "adjudicate-disposition",
    "adjudicate-done-when",
    "dual-plan-planner",
    "critique",
    "plan-single",
)
NOT_TO_BE_READ = ("critique", "plan-single", "reviewer")


def _sentences(text):
    """The text's sentences, whitespace folded."""
    return re.split(r"(?<=[.;])\s+", " ".join(text.split()))


def test_the_shipped_templates_name_the_activity_log_as_left_out():
    """Implements: TC-171"""
    # Where the activity log is excluded by name, it is in the shipped
    # templates: each judged brief's template names docs/log.md among what the
    # brief leaves out, the critique, single-plan and reviewer prompts as sent
    # tell the session not to read it, and the reviewer's diff scope excludes
    # it by path.
    from conftest import load_script

    prompts = load_script("prompts")
    left_out = re.compile(r"ABSENT|never|[Nn][Oo][Tt] read")
    for name in LEFT_OUT_IN_NOTES:
        text = (PROMPTS / (name + ".template.md")).read_text(encoding="utf-8")
        assert any("log.md" in s and left_out.search(s) for s in _sentences(text)), name
    for name in NOT_TO_BE_READ:
        text = (PROMPTS / (name + ".template.md")).read_text(encoding="utf-8")
        sent = prompts.strip_dispatcher_block(text)
        assert any(
            "docs/log.md" in s and re.search(r"[Nn][Oo][Tt] read|never read", s)
            for s in _sentences(sent)
        ), name
    reviewer = (PROMPTS / "reviewer.template.md").read_text(encoding="utf-8")
    assert "':(exclude)docs/log.md'" in prompts.strip_dispatcher_block(reviewer)


def test_the_adjudication_evidence_is_one_line_logs_and_name_status_only(monkeypatch):
    """Implements: TC-171"""
    # The adjudication brief's commit facts: a one-line, undecorated log and a
    # name-status diff of the range, never a commit body.
    from conftest import load_script

    ab = load_script("adjudicate_brief")
    calls = []

    def git(_root, *args):
        calls.append(args)
        out = "abc1234 a subject" if args[0] == "log" else "M\tsrc/a.py"
        return 0, out + "\n"

    monkeypatch.setattr(ab.ac, "git", git)
    facts, failure = ab._commit_facts("/nowhere", "aaa..bbb")
    assert failure is None, failure
    assert calls == [
        ("log", "--oneline", "--no-decorate", "aaa..bbb"),
        ("diff", "--name-status", "aaa..bbb"),
    ]
    assert "abc1234 a subject" in facts and "M\tsrc/a.py" in facts


def test_the_worker_prompt_clips_its_predecessors_log_and_diff_at_their_caps(
    tmp_path, monkeypatch
):
    """Implements: TC-171"""
    # The worker prompt's three reads, each clipped at its cap: a predecessor's
    # Deliverable at 200 characters, the branch's one-line undecorated log at 30
    # lines and its name-status diff at 60.
    from conftest import load_script

    brief = load_script("agent_brief")
    calls = []

    def git(_root, *args):
        calls.append(args)
        if args[0] == "log":
            return 0, "\n".join("c{:02d} subject".format(i) for i in range(50))
        return 0, "\n".join("M\tf{:02d}.py".format(i) for i in range(90))

    monkeypatch.setattr(brief, "git", git)
    rows = {
        "WI-005": {"Title": "the row", "Predecessors": "WI-001"},
        "WI-001": {"Title": "before", "Status": "done", "Deliverable": "d" * 300},
    }
    prompt = brief.worker_prompt(tmp_path, rows, "WI-005", "w", "0" * 7)
    assert ("log", "--oneline", "--no-decorate", "0000000..HEAD") in calls
    assert ("diff", "--name-status", "0000000..HEAD") in calls
    assert "d" * 200 + "…" in prompt and "d" * 201 not in prompt
    assert "c29 subject" in prompt and "c30 subject" not in prompt
    assert "… (20 more lines)" in prompt
    assert "f59.py" in prompt and "f60.py" not in prompt
    assert "… (30 more lines)" in prompt


def test_the_critique_brief_embeds_intent_recipe_and_rubric(tmp_path):
    """Implements: TC-171"""
    # The critique brief's inclusions: the in-scope SR's intent (requirement,
    # rationale, acceptance), its verifying case's Parameters, and the full text
    # of the rubric file that case names.
    from conftest import load_script

    brief = load_script("agent_brief")
    docs = tmp_path / "docs"
    for rel, text in (
        (
            "requirements/system-requirements.toml",
            '[requirement.SR-001]\ntitle = "Adder"\nrequirement = "SR-INTENT"\n'
            'rationale = "SR-WHY"\nacceptance_criteria = "SR-AC"\n',
        ),
        (
            "test/test-cases.toml",
            '[test.TC-001]\nverifies = ["SR-001"]\n'
            'parameters = "TC-RECIPE per docs/rubrics/r.md"\n',
        ),
        ("rubrics/r.md", "RUBRIC-BODY\n"),
    ):
        (docs / rel).parent.mkdir(parents=True, exist_ok=True)
        (docs / rel).write_text(text, encoding="utf-8")
    text = brief.critique_brief(tmp_path, docs, {"SR-001"})
    for part in ("SR-INTENT", "SR-WHY", "SR-AC", "TC-RECIPE", "RUBRIC-BODY"):
        assert part in text, (part, text)
