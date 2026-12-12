"""scripts/adjudicate_brief.py — the evidence an adjudication session's brief is
filled with, and the refusal that keeps a half-filled one from ever being sent
(WI-424; SN-026 x SN-032).

Four templates shipped, catalogued and consumed by NOTHING: every non-review
session, `ADJUDICATE` included, composed from the generic worker assignment, so
a row routed to a strong cross-family judge and then received an implementer's
instructions. These tests pin the seam that closed that, and — more
importantly — the two properties that make the seam safe to have at all:

  - **fill in full or refuse.** A judge's brief with a thin evidence section
    reads as an investigation that was run and found nothing, which is worse
    than the honest generic prompt. So every assembler is all-or-nothing, and
    the refusal names the missing derivation.
  - **the discriminator is DECLARED.** `Brief` is a typed cell, not a shape
    inferred from `SpecRef` — because that inference is provably ambiguous
    (an amended test-case row and an evidence-gap census row both cite the TC
    registry) and inferring from the Title is the `NEEDS-OPERATOR` fold.

Every shipped brief is routed, and that is pinned both ways: the routed set
equals the shipped set, and a row declaring a brief the kit no longer ships
refuses as an unknown one. What stays pinned ON PURPOSE is the refusal: a row
whose declared brief cannot be filled in full is HELD for an operator rather than
composed, because a test that accepted a brief with a slot filled by something
would be asserting the failure mode.

Implements: TC-161
"""

import csv
import io
import re
import subprocess
import sys

import pytest
from conftest import (
    declare_trunk,
    hooks_on,
    env_gate_skipif,
    load_script,
    pin_autocrlf,
    run_py,
    set_process_key,
    ROOT,
    SCRIPTS,
)

ab = load_script("adjudicate_brief")
plan_briefs = load_script("plan_briefs")
acceptance_record = load_script("acceptance_record")
baseline_snapshot = load_script("baseline_snapshot")
agent_loop = load_script("agent_loop")
wi_convert = load_script("wi_convert")
intake = load_script("intake")

from kitlib import sitting as ksitting  # noqa: E402  (scripts/ is on the path)

pytestmark = env_gate_skipif("git")


def _git(repo, *args):
    proc = subprocess.run(
        ["git", "-C", str(repo)] + list(args),
        capture_output=True,
        text=True,
        stdin=subprocess.DEVNULL,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    return proc.stdout.strip()


def _repo(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init")
    hooks_on(repo)  # every route refuses a checkout without hooks
    pin_autocrlf(repo)  # WI-461/WI-465; see conftest.pin_autocrlf
    _git(repo, "config", "user.email", "loop@example.com")
    _git(repo, "config", "user.name", "Loop Test")
    # The scaffold's rule: out/ (locks, raw run logs) is runtime state, never
    # tracked — the session's clean-tree DONE check depends on it.
    (repo / ".gitignore").write_text("out/\n", encoding="utf-8")
    return repo


def _write_rows(repo, rows):
    work = repo / "docs" / "work"
    work.mkdir(parents=True, exist_ok=True)
    for cells in rows:
        row = {column: "" for column in wi_convert.COLUMNS}
        row.update(cells)
        row["Status"] = row.get("Status") or "queued"
        wi_convert.write_spec_file(work, row)


SPINE_SRS = (
    "SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Priority,"
    "Verification,Status,Phase,Area\n"
    "SR-001,Adds,SN-001,The system shall add two numbers.,arithmetic is the "
    "demo,the sum is right,Must,Test,Accepted,P1,core\n"
)
SPINE_LLRS = (
    "LLR-ID,SR-Refs,Title,Module,CodeSymbol,Detail,TestRefs,Status,Component,Phase\n"
    "LLR-001,SR-001,add impl,src/demo.py,add,add() returns a + b.,TC-001,"
    "Accepted,,P1\n"
)
SPINE_TCS = (
    "TC-ID,Verifies,Level,Method,Tier,Expected,Automated,Evidence,Status,Phase\n"
    'TC-001,LLR-001,unit,run pytest,fast,"add(2, 2) == 4",yes,'
    "tests/test_demo.py::test_add,Accepted,P1\n"
)


# --- the disposition brief (SN-031) -------------------------------------------


def _disposition_repo(tmp_path, with_report=True):
    """A repo whose lane closed into `partial/` and (optionally) left the
    immutable per-close report the disposition brief is built around."""
    repo = _repo(tmp_path)
    (repo / "seed.txt").write_text("seed\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "seed")
    base = _git(repo, "rev-parse", "HEAD")
    (repo / "half.txt").write_text("half\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "half the ask")
    tip = _git(repo, "rev-parse", "HEAD")

    _write_rows(
        repo,
        [
            {"WI-ID": "WI-300", "Title": "the whole ask", "Status": "partial"},
            {
                "WI-ID": "WI-301",
                "Title": "dispose: the close recorded at docs/handbacks/",
                "SafetyClass": "adjudication",
                "Brief": "disposition",
                "SpecRef": "docs/work/partial/WI-300-the-whole-ask.md",
            },
        ],
    )
    if with_report:
        reports = repo / "docs" / "handbacks"
        reports.mkdir(parents=True)
        (reports / "WI-300-lane.md").write_text(
            "+++\n"
            'wi = "WI-300"\n'
            'branch = "lane"\n'
            'claimed_outcome = "partial"\n'
            'reason = "ran out of runway"\n'
            'commit_range = "{}..{}"\n'
            'suggested_tier = "medium"\n'
            'keep_commits = ["{}"]\n'
            "discard_commits = []\n"
            'split_decided_by = "lane"\n'
            "+++\n\n## What happened\n\nDelivered half of it.\n".format(
                base[:10], tip[:10], tip[:10]
            ),
            encoding="utf-8",
        )
    return repo


DISPOSITION_ROW = {
    "WI-ID": "WI-301",
    "SafetyClass": "adjudication",
    "Brief": "disposition",
    "SpecRef": "docs/work/partial/WI-300-the-whole-ask.md",
}


def test_the_disposition_brief_carries_the_report_the_spec_and_the_commit_facts(
    tmp_path,
):
    """Every slot from a real derivation: `SpecRef` names the closed spec, the
    spec's id finds the IMMUTABLE per-close report (the event's identity —
    SR-144), and the report's TYPED `commit_range` field drives the git facts.
    No slot is a placeholder and none is left unfilled."""
    repo = _disposition_repo(tmp_path)
    text, why = ab.compose(repo, DISPOSITION_ROW, repo / "docs/reviews/v.md")
    assert why is None, why
    # The brief, not the worker assignment.
    assert "You are an INDEPENDENT adjudicator" in text
    assert "the thing under judgement, not a premise" in text
    # The report, verbatim and labelled as a CLAIM.
    assert 'claimed_outcome = "partial"' in text
    assert "Delivered half of it." in text
    # The spec as the lane received it, and the commit facts (log + name-status).
    assert 'title = "the whole ask"' in text
    assert "half the ask" in text and "A\thalf.txt" in text
    assert "holds no commits" not in text
    # Fill is strict in both directions, so a leftover slot cannot survive —
    # this asserts the OUTPUT carries no hole, which is the property that
    # matters to the session that reads it.
    assert re.findall(r"\{[a-z_]+\}", text) == []
    # The typed verdict line, and the path it must be written to.
    assert "OUTCOME: COMPLETE|PARTIAL|CANCELLED successors=N" in text
    assert str(repo / "docs/reviews/v.md") in text


def test_a_clean_close_has_no_report_so_the_disposition_brief_is_refused(tmp_path):
    """`intake._complete_spot_checks` mints a disposition row for a PASSING close,
    which writes no report. The brief is built around the lane's report, so
    composing one here would ask the judge to rule on an absence — the refusal
    names what is missing, and the caller HOLDS the row rather than
    downgrading it to a build."""
    repo = _disposition_repo(tmp_path, with_report=False)
    text, why = ab.compose(repo, DISPOSITION_ROW, repo / "docs/reviews/v.md")
    assert text is None
    assert "no per-close report" in why and "docs/handbacks" in why


def test_a_report_without_a_typed_commit_range_is_refused(tmp_path):
    """`commit_range` is a TYPED frontmatter field, and `{evidence}` is derived
    from it alone — never from a substring search of the report body. An
    unreadable range refuses rather than shipping a brief whose COMMIT FACTS
    section is empty."""
    repo = _disposition_repo(tmp_path)
    report = repo / "docs" / "handbacks" / "WI-300-lane.md"
    report.write_text(
        report.read_text(encoding="utf-8").replace(
            "commit_range", "not_the_commit_range"
        ),
        encoding="utf-8",
    )
    text, why = ab.compose(repo, DISPOSITION_ROW, repo / "docs/reviews/v.md")
    assert text is None
    assert "commit_range" in why


def _declare_range(repo, span):
    """Rewrite the fixture report's typed `commit_range` to `span`."""
    report = repo / "docs" / "handbacks" / "WI-300-lane.md"
    report.write_text(
        re.sub(
            r'commit_range = "[^"]*"',
            'commit_range = "{}"'.format(span),
            report.read_text(encoding="utf-8"),
        ),
        encoding="utf-8",
    )


def test_a_close_whose_range_is_empty_composes_and_says_it_holds_no_commits(
    tmp_path,
):
    """A lane that stopped before its first commit closes with `X..X`: the
    range resolves and holds nothing. That is a fact for the judge, not a
    failure to derive one, so the brief composes and its COMMIT FACTS say the
    range is empty (WI-901: it used to refuse as if git could not resolve it)."""
    repo = _disposition_repo(tmp_path)
    tip = _git(repo, "rev-parse", "HEAD")[:10]
    span = "{}..{}".format(tip, tip)
    _declare_range(repo, span)
    text, why = ab.compose(repo, DISPOSITION_ROW, repo / "docs/reviews/v.md")
    assert why is None, why
    assert "the range {} holds no commits".format(span) in text
    assert "A\thalf.txt" not in text
    assert re.findall(r"\{[a-z_]+\}", text) == []


def test_a_range_git_cannot_resolve_refuses_naming_gits_failure(tmp_path):
    """A range naming commits this repository does not have still refuses, and
    the reason carries git's own failure rather than a paraphrase of it."""
    repo = _disposition_repo(tmp_path)
    _declare_range(repo, "0000000..1111111")
    text, why = ab.compose(repo, DISPOSITION_ROW, repo / "docs/reviews/v.md")
    assert text is None
    assert "0000000..1111111" in why
    assert "fatal:" in why


# --- the evidence-gap brief (SN-030 rung 6) -----------------------------------------


# THE EVIDENCE-GAP FIXTURE'S DEFAULT MOVED OUT OF VOCABULARY AT D-9 STEP 5, and the
# move is a finding rather than a tidy-up. `evidence_gap_census` names an evidence gap by
# EXEMPTION — anything outside `dispatch._GAP_EXEMPT_STATUSES` is a gap — and this fixture
# used `Planned`, the one LIVE value that sat outside it. OI-30 D1 folded
# `Planned` into `Accepted`, and the narrowed enum is now EXACTLY the exempt set,
# so no conformant repo can carry an evidence gap any more. `Implemented` is the honest
# remaining population: the value a downstream repo mid-migration still carries,
# which the integrity floor names and this rung still judges. That the rung is
# otherwise vacuous on a migrated tree is recorded for the sitting (log
# 2026-08-15m) — it is the step-2 note's own "deleted feature" hazard arriving
# through the rename rather than through the exempt set.
def _evidence_gap_repo(tmp_path, tc_status="Implemented"):
    repo = _repo(tmp_path)
    req = repo / "docs" / "requirements"
    req.mkdir(parents=True)
    (req / "system-requirements.csv").write_text(SPINE_SRS, encoding="utf-8")
    (req / "low-level-requirements.csv").write_text(SPINE_LLRS, encoding="utf-8")
    tests = repo / "docs" / "test"
    tests.mkdir(parents=True)
    (tests / "test-cases.csv").write_text(
        SPINE_TCS.replace(",Accepted,", "," + tc_status + ","), encoding="utf-8"
    )
    _write_rows(
        repo,
        [
            {
                "WI-ID": "WI-200",
                "Title": "shipped the adder",
                "Status": "done",
                "SR-Refs": "SR-001",
                "Deliverable": "shipped",
            },
            {
                "WI-ID": "WI-301",
                "Title": "adjudicate evidence gap TC-001",
                "SafetyClass": "adjudication",
                "Brief": "evidence-gap",
                "SpecRef": "docs/test/test-cases.toml",
            },
        ],
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "seed")
    return repo


EVIDENCE_GAP_ROW = {
    "WI-ID": "WI-301",
    "SafetyClass": "adjudication",
    "Brief": "evidence-gap",
    "SpecRef": "docs/test/test-cases.toml",
}


def test_the_evidence_gap_brief_carries_the_live_census_and_the_obligation_it_covers(
    tmp_path,
):
    """`{tcs}` is assembled from the TC REGISTRY — the census line alone carries
    no Method/Expected/Evidence — and `{spine}` from the SR/LLR rows its
    parsed targets name. The census is RE-RUN here, not remembered, so the
    judge rules on the state of the world it is actually in."""
    repo = _evidence_gap_repo(tmp_path)
    text, why = ab.compose(repo, EVIDENCE_GAP_ROW, repo / "docs/reviews/v.md")
    assert why is None, why
    assert "the registry stores no test RESULT" in text
    # The TC row's own cells, joined from the registry.
    assert "- TC-001 — verifies LLR-001 — Status Implemented" in text
    assert "Method/Expected: run pytest / add(2, 2) == 4" in text
    assert "tests/test_demo.py::test_add" in text
    # The obligation the test exists to prove.
    assert "- LLR-001 — add() returns a + b." in text
    assert re.findall(r"\{[a-z_]+\}", text) == []
    assert "OUTCOME: DRAFTED|NEEDS-JUDGEMENT cases=N drafts=M" in text


# `Founded` replaced `Modified` at D-9 steps 7/8: the exempt set is the whole
# closed enum, so the parametrization is the enum itself.
@pytest.mark.parametrize("green", ["Accepted", "Drafted", "Founded"])
def test_a_census_that_has_come_clean_refuses_rather_than_briefing_an_empty_one(
    tmp_path, green
):
    """The gap can close between the mint and the claim. Re-running the census
    is what makes that observable: an empty `{tcs}` would read as "we looked
    and there is nothing", which is exactly the hollow section the fill rule
    exists to prevent."""
    repo = _evidence_gap_repo(tmp_path, tc_status=green)
    text, why = ab.compose(repo, EVIDENCE_GAP_ROW, repo / "docs/reviews/v.md")
    assert text is None
    assert "census is now empty" in why


# `Verifies` is required too, but it cannot be driven through the census: a row
# with no targets is not a gap by definition (`evidence_gap_census` skips it), so the
# empty-census refusal fires first. It stays in `TC_CELLS` as a guard for any
# future caller that does not come through the census.
@pytest.mark.parametrize("cell", [c for c in ab.TC_CELLS if c != "Verifies"])
def test_a_tc_row_missing_any_listed_cell_refuses_rather_than_rendering_a_dash(
    tmp_path, cell
):
    """The empty-census refusal, one level down. A dash in an evidence listing
    reads as "looked for, not applicable" when the truth is "the registry never
    said" — and this brief's whole method is *run the cited evidence and say
    what you observed*, which a row missing its Evidence/Method/Expected cannot
    support. So every listed cell is required, and the refusal names it."""
    repo = _evidence_gap_repo(tmp_path)
    tcs = repo / "docs" / "test" / "test-cases.csv"
    header, row = tcs.read_text(encoding="utf-8").splitlines()[:2]
    cells = next(csv.reader([row]))
    cells[next(csv.reader([header])).index(cell)] = ""
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows([next(csv.reader([header])), cells])
    tcs.write_text(out.getvalue(), encoding="utf-8")
    text, why = ab.compose(repo, EVIDENCE_GAP_ROW, repo / "v.md")
    assert text is None
    assert cell in why and "placeholder" in why


def test_a_target_with_no_normative_text_refuses(tmp_path):
    """A target that does not resolve — or whose normative cell is empty — is
    RETURNED by `_spine_excerpt`, never silently dropped. A dropped target
    leaves a `{spine}` section that still looks complete, which is the
    half-filled brief in its quietest form."""
    repo = _evidence_gap_repo(tmp_path)
    llrs = repo / "docs" / "requirements" / "low-level-requirements.csv"
    llrs.write_text(
        llrs.read_text(encoding="utf-8").replace("add() returns a + b.", ""),
        encoding="utf-8",
    )
    text, why = ab.compose(repo, EVIDENCE_GAP_ROW, repo / "v.md")
    assert text is None
    assert "LLR-001" in why and "placeholder" in why


# --- the discriminator, and every shipped brief routed ------------------------


def test_the_discriminator_is_the_declared_cell_not_the_specref(tmp_path):
    """THE MEASURED REASON the schema cost was paid. `intake._amendment_drafts`
    sets `specref` to the amended registry, so an amendment to a TEST-CASE row
    carries exactly the `SpecRef` an evidence-gap census row carries. Under a
    SpecRef-derived discriminator the amendment row would receive the evidence-gap
    brief — two briefs whose instructions contradict each other. The declared
    cell tells them apart on identical SpecRefs."""
    repo = _evidence_gap_repo(tmp_path)
    same_specref = dict(EVIDENCE_GAP_ROW, Brief="amendment")
    routed, _why = ab.compose(repo, EVIDENCE_GAP_ROW, repo / "v.md")
    other, why = ab.compose(repo, same_specref, repo / "v.md")
    assert "the registry stores no test RESULT" in routed
    assert other is None and "amendment" in why


def test_every_shipped_brief_is_routed_and_the_retired_one_is_gone(tmp_path):
    """There is no unrouted brief any more, and that is a claim worth pinning
    both ways.

    `conflict` was unrouted for THREE reasons at once — nothing minted such a
    row, no assembler filled its slots, and nothing read the `needs=` its own
    grammar demanded — so it was retired rather than filled, and `consolidate`
    carries its three questions plus the exit it lacked. A row declaring the
    retired key must therefore refuse as an UNKNOWN brief, not as one whose
    assembler is missing: the kit no longer ships it at all.

    `amendment` was the other unrouted one until D-9 step 4b — see the tests
    below, which are its positive successors."""
    repo = _repo(tmp_path)
    assert set(ab.ROUTED) == set(ab.BRIEF_PROMPTS)
    text, why = ab.compose(repo, {"WI-ID": "WI-9", "Brief": "conflict"}, repo / "v.md")
    assert text is None and "unknown brief" in why
    assert "conflict" not in ab.BRIEF_PROMPTS
    # ...and the no-brief refusal is still reachable, so the rule-3 HOLD does
    # not quietly become dead code.
    assert ab.compose(repo, {"WI-ID": "WI-9"}, repo / "v.md")[1]


def test_an_absent_or_unknown_brief_refuses_rather_than_guessing(tmp_path):
    repo = _repo(tmp_path)
    _text, why = ab.compose(repo, {"WI-ID": "WI-9"}, repo / "v.md")
    assert "declares no `brief`" in why
    _text, why = ab.compose(repo, {"WI-ID": "WI-9", "Brief": "typo"}, repo / "v.md")
    assert "unknown brief" in why


def test_every_routed_brief_names_a_shipped_template():
    """`ROUTED` is derived from the assembler table, so a brief cannot be
    declared routed without one — and every key must resolve to a real
    shipped prompt."""
    assert set(ab.ROUTED) <= set(ab.BRIEF_PROMPTS)
    prompts = load_script("prompts")
    for brief in ab.BRIEF_PROMPTS:
        assert prompts.load(ab.BRIEF_PROMPTS[brief])


# --- the mint declares it (intake) --------------------------------------------


def test_no_mint_can_declare_a_brief_the_kit_does_not_ship():
    """The declaration is written where the knowledge is — the mint knows which
    judgement it is asking for — and it is now LOAD-BEARING in the expensive
    direction: a declared brief the kit cannot compose HOLDS the row for an
    operator. So a typo'd or invented value would not degrade quietly, it would
    stop an unattended run.

    Deliberately NOT asserted: that every mint site declares one. Two arms
    (the report-less cancellation, the clean-close spot check) declare none on
    purpose, because the kit ships no brief for them and a false declaration
    would page an operator for routine work.

    EVERY MINT SOURCE IS SCANNED, not just `intake`: the consolidation census
    lives in its own module (its decision half is testable with no repository)
    and declares `consolidate` there, so a guard reading `intake.py` alone would
    have gone vacuous for the newest brief on the day it landed. The checkpoint
    re-judge decision is the third source for the same reason: it declares
    `rejudge` in its own module and intake only files what it drafts."""
    declared = set()
    for module in (intake, load_script("consolidate"), load_script("rejudge")):
        source = (module.__file__ or "").strip()
        assert source
        with open(source, encoding="utf-8") as handle:
            text = handle.read()
        declared |= set(re.findall(r'"brief":\s*"([^"]*)"', text))
        declared |= set(re.findall(r'^BRIEF = "([^"]*)"', text, re.M))
    assert declared, "no brief declarations found — guard vacuous"
    assert declared <= set(ab.BRIEF_PROMPTS), sorted(declared - set(ab.BRIEF_PROMPTS))
    # Every brief the kit can actually serve must be declared somewhere, or the
    # routed briefs would have no producer of rows at all. The TWO exceptions
    # are in-lane sittings no merge mints: the combined lane-checkpoint sitting
    # (WI-841), which composes the in-lane judgements a lane owes before it
    # merges, every kind of which is itself declared here; and the dispute
    # sitting (WI-865), which rules a review finding the lane contests. The
    # coordinator's in-lane cycle produces both.
    assert set(ab.ROUTED) - {ab.COMBINED, ab.DISPUTE} <= declared
    assert set(ab.COMBINABLE) <= declared


# --- the session provably receives it (fake-CLI prompts.txt capture) ----------

# The fake agent CLI: it records every prompt it is handed, then behaves as the
# brief it was given tells it to. An ADJUDICATOR session writes the typed
# verdict line to the declared path and ends its commit with the result
# trailer; anything else is a worker assignment and builds. Which branch it
# takes is decided by the brief's own words, so a session that received the
# WRONG prompt cannot accidentally satisfy the assertion.
FAKE_AGENT = r"""
import argparse, pathlib, re, subprocess, sys
ap = argparse.ArgumentParser()
ap.add_argument("--control", required=True)
ap.add_argument("--model", default="")
ap.add_argument("-p", "--prompt", default="")
args, _ = ap.parse_known_args()
ctl = pathlib.Path(args.control)
with open(str(ctl / "prompts.txt"), "a", encoding="utf-8") as fh:
    fh.write("=== session ===\n" + args.prompt + "\n")
if "INDEPENDENT adjudicator" in args.prompt:
    where = re.search(r"Write your verdict to (\S+)", args.prompt).group(1)
    # `.` joins `:` in the strip set: the amendment template ends its sentence
    # with a period, so the greedy \S+ swallows it and the verdict landed at
    # "<path>." — a file the checker never looks at, so the row stayed open.
    vpath = pathlib.Path(where.rstrip(":."))
    wi = re.search(r"trailer .WI: (WI-\d+).", args.prompt).group(1)
    line = (ctl / "verdict").read_text(encoding="utf-8").strip()
    # NONE models the judge that commits but never rules: the WI trailer that
    # makes a WORKER done, with no verdict artifact behind it.
    if line != "NONE":
        vpath.parent.mkdir(parents=True, exist_ok=True)
        vpath.write_text(
            "- [MINOR] the claim -> why -> the concrete change\n" + line + "\n",
            encoding="utf-8",
        )
        subprocess.run(["git", "add", str(vpath)], check=True)
    else:
        pathlib.Path("ruled-on-nothing.txt").write_text("", encoding="utf-8")
        subprocess.run(["git", "add", "-A"], check=True)
    subprocess.run(
        ["git", "commit", "-q", "-m", "adjudication verdict\n\nWI: " + wi + "\n"],
        check=True,
    )
    sys.exit(0)
wi = re.search(r"- WI: (WI-\d+)", args.prompt).group(1)
pathlib.Path("work-" + wi + ".txt").write_text("built", encoding="utf-8")
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(
    ["git", "commit", "-q", "-m", "build " + wi + "\n\nWI: " + wi + "\n"], check=True
)
sys.exit(0)
"""


def _session(tmp_path, repo, wi, verdict_line):
    """Run the real loop against the fake CLI on a claimed train branch;
    return `(proc, prompts_text, control_dir)`. The branch the repository is
    on is declared its trunk before the train branch is cut from it."""
    declare_trunk(repo, _git(repo, "symbolic-ref", "--short", "HEAD").strip())
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "declare the trunk")
    _git(repo, "checkout", "-q", "-b", "llm/train/t1")
    ctl = tmp_path / "ctl"
    ctl.mkdir()
    (ctl / "verdict").write_text(verdict_line, encoding="utf-8")
    fake = tmp_path / "fake_agent.py"
    fake.write_text(FAKE_AGENT, encoding="utf-8")
    template = '"{}" "{}" --control "{}" --model {{model}} -p {{prompt}}'.format(
        sys.executable, fake, ctl
    )
    proc = run_py(
        [
            SCRIPTS / "agent_loop.py",
            "--root",
            repo,
            "--agent-cmd",
            template,
            "--pause",
            "0",
            "--model",
            "test",
            "--max-iterations",
            "3",
            "--wi",
            wi,
            "--train",
            "t1",
        ],
        cwd=repo,
    )
    captured = ctl / "prompts.txt"
    return proc, (captured.read_text(encoding="utf-8") if captured.is_file() else "")


def test_a_disposition_rows_session_receives_the_disposition_brief(tmp_path):
    """The end-to-end checks: a claimed adjudication row's session is handed ITS
    OWN brief — not the worker assignment — and the typed verdict line the
    brief demands lands at the declared path."""
    repo = _disposition_repo(tmp_path)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "registry + report")
    proc, prompts = _session(tmp_path, repo, "WI-301", "OUTCOME: PARTIAL successors=1")
    assert proc.returncode == agent_loop.EXIT_DONE, proc.stdout + proc.stderr
    # The disposition brief, with its assembled evidence — and NOT the worker
    # assignment's assignment block.
    assert "wearing a DIFFERENT hat from the lane that stopped" in prompts
    assert 'claimed_outcome = "partial"' in prompts
    assert "A\thalf.txt" in prompts
    assert "- WI: WI-301 —" not in prompts
    assert "resume from docs/status.md" not in prompts
    # The verdict is a recorded, committed artefact at the path the brief named.
    verdicts = sorted((repo / "docs" / "reviews").rglob("*ADJUDICATE*.md"))
    assert len(verdicts) == 1, verdicts
    assert "OUTCOME: PARTIAL successors=1" in verdicts[0].read_text(encoding="utf-8")


def test_an_evidence_gap_rows_session_receives_the_evidence_gap_brief(tmp_path):
    repo = _evidence_gap_repo(tmp_path)
    proc, prompts = _session(
        tmp_path, repo, "WI-301", "OUTCOME: DRAFTED cases=1 drafts=1"
    )
    assert proc.returncode == agent_loop.EXIT_DONE, proc.stdout + proc.stderr
    assert "the registry stores no test RESULT" in prompts
    assert "- TC-001 — verifies LLR-001 — Status Implemented" in prompts
    assert "- LLR-001 — add() returns a + b." in prompts
    assert "- WI: WI-301 —" not in prompts
    verdicts = sorted((repo / "docs" / "reviews").rglob("*ADJUDICATE*.md"))
    assert len(verdicts) == 1, verdicts
    assert "OUTCOME: DRAFTED" in verdicts[0].read_text(encoding="utf-8")


def test_an_unfillable_declared_brief_HOLDS_rather_than_dispatching_a_builder(
    tmp_path,
):
    """FAIL CLOSED, end to end. A row that declares a brief the kit cannot
    assemble never reaches a session at all: the loop pages instead.

    This is the property the whole seam turns on. Falling back to the ordinary
    assignment here would re-open the defect WI-424 exists to close — the judge
    briefed as a builder — on a routinely minted path, and it would do it
    QUIETLY, since a builder session ends DONE like any other. `EXIT_NEEDS_OPERATOR`
    is also what makes the hold durable: `dispatch._lane_close` turns it into a
    `handback.close_partial`, whose `blockref` keeps an unattended run from
    re-picking the row."""
    repo = _disposition_repo(tmp_path, with_report=False)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "registry")
    proc, prompts = _session(tmp_path, repo, "WI-301", "unused")
    assert proc.returncode == agent_loop.EXIT_NEEDS_OPERATOR, proc.stdout + proc.stderr
    # No session ran at all — not a judge's, and emphatically not a builder's.
    assert prompts == ""
    assert "no usable brief" in proc.stdout
    assert "no per-close report" in proc.stdout
    assert "would brief the judge as a builder" in proc.stdout
    # ...and no work was committed under the row.
    assert "WI-301" not in _git(repo, "log", "--format=%(trailers:key=WI,valueonly)")


def test_the_live_amendment_mint_is_now_BRIEFED_not_held(tmp_path):
    """THE CAPABILITY UNLOCK (D-9 step 4b). `intake._amendment_drafts` mints
    `brief = "amendment"` routinely, and until the snapshot landed every one of
    those rows HELD for an operator — the largest live hold in the machinery. Two
    things blocked it, and the snapshot answers both: the `{rows}` producer
    selected on a status literal that the minting condition excluded by
    construction, and `{baseline}` resolved to the amendment commit itself, i.e.
    the text under judgement as its own accepted anchor.

    This is the inverse of the test it replaces: the row now composes."""
    repo = _amendment_repo(tmp_path)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "seed")
    verdict = "- [MEANING] SR-001 Requirement -> add -> refuse floats -> moved\n"
    proc, prompts = _session(
        tmp_path, repo, "WI-301", verdict + "VERDICT: MEANING rows=1"
    )
    assert proc.returncode == agent_loop.EXIT_DONE, proc.stdout + proc.stderr
    # The judge received the amendment brief, with the snapshot as its anchor
    # and the before/after the model computed — not the generic worker prompt.
    assert "Did this amendment change the requirement's MEANING" in prompts
    assert baseline_snapshot.SNAPSHOT_DIR in prompts
    assert "The system shall add two numbers." in prompts  # the blessed text
    assert "refuse floats" in prompts  # the text under judgement


def _spine_repo(tmp_path):
    """A repo carrying the demo spine and nothing else — the base both the
    evidence-gap and the amendment fixtures build on. Written separately from
    `_evidence_gap_repo` because that one also mints its OWN `WI-301`, and a second
    row with the same id would leave the loader picking between two briefs."""
    repo = _repo(tmp_path)
    req = repo / "docs" / "requirements"
    req.mkdir(parents=True)
    (req / "system-requirements.csv").write_text(SPINE_SRS, encoding="utf-8")
    (req / "low-level-requirements.csv").write_text(SPINE_LLRS, encoding="utf-8")
    tests = repo / "docs" / "test"
    tests.mkdir(parents=True)
    (tests / "test-cases.csv").write_text(SPINE_TCS, encoding="utf-8")
    return repo


def _amend(repo):
    """Move SR-001's `Requirement` — an ACCEPTED cell — leaving its Status put.
    This is the D-9 shape exactly: the text changed and nothing flipped."""
    srs = repo / "docs" / "requirements" / "system-requirements.csv"
    srs.write_text(
        srs.read_text(encoding="utf-8").replace(
            "The system shall add two numbers.",
            "The system shall add two integers and refuse floats.",
        ),
        encoding="utf-8",
    )


def _amendment_repo(tmp_path):
    """A repo with a spine, an accepted snapshot, an amended accepted cell, and
    the adjudication row `intake` would have minted for it — scope included,
    because the mint writes the rows it routes into `Adjudicates` and a row
    without one is a row it can no longer produce."""
    repo = _spine_repo(tmp_path)
    baseline_snapshot.copy_live(repo, seed=True)
    _amend(repo)
    _write_rows(
        repo,
        [
            {
                "WI-ID": "WI-301",
                "Title": "adjudicate: SR-001 - accepted cell(s) amended",
                "SafetyClass": "adjudication",
                "Brief": "amendment",
                "Adjudicates": "SR-001",
                "SpecRef": "docs/requirements/system-requirements.toml",
            }
        ],
    )
    return repo


# The amendment row as `intake` mints it: brief AND scope (`_fa_row`'s reason).
def _am_row(**over):
    row = {"WI-ID": "WI-301", "Brief": "amendment", "Adjudicates": "SR-001"}
    row.update(over)
    return row


def test_the_amendment_brief_carries_the_snapshot_as_its_anchor(tmp_path):
    # Rule 1, mechanized for this brief: the anchor must be the text an operator
    # blessed BEFORE the change, never the change itself. Both halves are
    # asserted — the before text is present, and it is labelled as not being
    # the thing under judgement.
    repo = _amendment_repo(tmp_path)
    values, why = ab.amendment_brief.amendment_values(repo, _am_row())
    assert why is None, why
    assert baseline_snapshot.SNAPSHOT_DIR in values["baseline"]
    assert "not the change under judgement" in values["baseline"]
    assert "The system shall add two numbers." in values["rows"]  # before
    assert "refuse floats" in values["rows"]  # after


def test_only_ACCEPTED_cells_reach_the_judge(tmp_path):
    # A trace cell no adjudicator judges is ruled outside acceptance (§A5.1),
    # so asking a judge to rule "meaning or clarity" on a moved Phase cell asks
    # a question the ruling already answers. Drive it: move ONLY such a cell.
    # (A routed link is shown beside the accepted cells since WI-1069:
    # `tests/test_amendment_brief_links.py`.)
    repo = _spine_repo(tmp_path)
    baseline_snapshot.copy_live(repo, seed=True)
    srs = repo / "docs" / "requirements" / "system-requirements.csv"
    srs.write_text(
        srs.read_text(encoding="utf-8").replace(
            ",Test,Accepted,P1,", ",Test,Accepted,P9,"
        ),
        encoding="utf-8",
    )
    values, why = ab.amendment_brief.amendment_values(repo, _am_row())
    # Stronger than "the cell is filtered out of the listing": a traced-only
    # change never makes the row DRIFT in the first place, so it does not reach
    # the model, the brief, or a judge. One ruling (§A5.1), enforced once.
    assert values is None
    assert "differs from its" in why, why


def test_with_no_snapshot_the_brief_HOLDS_and_says_FIRST_ACCEPTANCE(tmp_path):
    # The honest degrade, and it is a HOLD rather than a brief. A repo that has
    # never signed has no accepted anchor at all, so "did this amendment change
    # the meaning?" is not the question its rows pose. Fabricating an anchor is
    # the failure rule 1 exists to prevent; rendering a before/after with an
    # empty before is the failure rule 2 exists to prevent. Naming the state is
    # neither.
    repo = _spine_repo(tmp_path)
    assert not baseline_snapshot.exists(repo)
    values, why = ab.amendment_brief.amendment_values(repo, _am_row())
    assert values is None
    assert "FIRST-ACCEPTANCE" in why and "no accepted anchor" in why


def test_the_MEANING_aftermath_is_DERIVED_from_the_dial_not_left_to_the_judge(tmp_path):
    # done-when 3 (operator ruling 2026-09-01). This template used to end "the
    # flip, if one is owed, is the mechanical tool's act, not yours" — true when
    # written, and FALSE since OI-45 ruled (b) retired that tool
    # (intake._apply_flips writes nothing, permanently). So a MEANING verdict on
    # a loop-held rung ended at a brief nobody was owed, which contradicts the
    # loop-held doctrine. What replaces it is not a longer sentence but a
    # DERIVED one: the dial is a repo declaration the judge would otherwise have
    # to go read mid-verdict, which is the shape that produces a session
    # confidently performing the operator's act.
    repo = _amendment_repo(tmp_path)
    row = _am_row()

    set_process_key(repo, "authority", "operator_accepts_through", "DevStg-Needs")
    values, why = ab.amendment_brief.amendment_values(repo, row)
    assert why is None, why
    assert "RELEASED" in values["aftermath"]
    assert "[MEANING+BLESS]" in values["aftermath"]
    assert "later act turn" in values["aftermath"]

    set_process_key(repo, "authority", "operator_accepts_through", "DevStg-Release")
    values, why = ab.amendment_brief.amendment_values(repo, row)
    assert why is None, why
    assert "still HOLDS for an operator" in values["aftermath"]
    assert "the signature is the operator's" in values["aftermath"]

    # ...and the retired sentence never reaches the JUDGE, which is the property
    # that matters: a brief that says both things is worse than one that says
    # the wrong thing. It survives in the dispatcher notes — stripped before
    # sending — as the record of why this slot exists at all.
    text, why = ab.compose(repo, row, repo / "docs/reviews/v.md")
    assert why is None, why
    assert "the mechanical tool's act, not yours" not in text
    assert "the signature is the operator's" in text  # the aftermath landed instead
    assert re.findall(r"\{[a-z_]+\}", text) == []
    template = (
        SCRIPTS.parent / "prompts" / "adjudicate-amendment.template.md"
    ).read_text(encoding="utf-8")
    assert "the mechanical tool's act, not yours" in template  # in the NOTES only


_NEED_TOML = (
    "[need.SN-001]\n"
    'status = "Accepted"\n'
    'need = "{}"\n'
    'why = "why"\n'
    'priority = "M"\n'
    'acceptance = "ac"\n'
)


def _need_amendment_repo(tmp_path):
    """The demo spine plus one accepted need, seeded, then the need amended —
    the shape the widened amendment mint routes (OI-100 gap 1)."""
    repo = _spine_repo(tmp_path)
    needs = repo / "docs" / "requirements" / "stakeholder-needs.toml"
    needs.write_text(_NEED_TOML.format("a team can use it"), encoding="utf-8")
    baseline_snapshot.copy_live(repo, seed=True)
    needs.write_text(_NEED_TOML.format("a team can use the kit"), encoding="utf-8")
    return repo


def test_a_need_scoped_amendment_row_composes_with_its_before_and_after(tmp_path):
    """Implements: TC-161"""
    # OI-100 gap 1 (WI-791): the mint now routes need amendments, so the brief
    # must render them. The SR-chain model holds no need, so before WI-791 a
    # need-scoped row refused as "nothing in scope" and held for an operator.
    repo = _need_amendment_repo(tmp_path)
    values, why = ab.amendment_brief.amendment_values(
        repo, _am_row(Adjudicates="SN-001")
    )
    assert why is None, why
    assert re.findall(r"^- (\S+) (\S+)", values["rows"], re.M) == [("SN", "SN-001")]
    assert "a team can use it" in values["rows"]  # before
    assert "a team can use the kit" in values["rows"]  # after
    assert "stakeholder-needs" in values["baseline"]


_ASSUMPTION_TOML = (
    "[assumption.DA-001]\n"
    'effect_at = ["B-001"]\n'
    'assumption = "{}"\n'
    'holds_when = "always"\n'
    'obstacle = "never"\n'
    'status = "Accepted"\n'
    "\n[surrogate.SUR-001]\n"
    'name = "the stand-in"\n'
    'emulates = ["EXT-001"]\n'
    'description = "{}"\n'
    'status = "Accepted"\n'
)


def test_assumption_and_surrogate_scoped_amendment_rows_compose_within_their_scope(
    tmp_path,
):
    """LLR-167: an assumption- or surrogate-scoped amendment row composes with
    the drifted row's accepted cells before and after, and only the rows its
    Adjudicates scope names are rendered.

    Implements: TC-161
    """
    repo = _spine_repo(tmp_path)
    path = repo / "docs" / "requirements" / "assumptions.toml"
    path.write_text(
        _ASSUMPTION_TOML.format("it holds", "old stand-in"), encoding="utf-8"
    )
    baseline_snapshot.copy_live(repo, seed=True)
    path.write_text(
        _ASSUMPTION_TOML.format("it holds, mostly", "new stand-in"), encoding="utf-8"
    )
    values, why = ab.amendment_brief.amendment_values(
        repo, _am_row(Adjudicates="DA-001;SUR-001")
    )
    assert why is None, why
    shown = re.findall(r"^- (\S+) (\S+)", values["rows"], re.M)
    assert shown == [("DA", "DA-001"), ("SUR", "SUR-001")], values["rows"]
    # Each row's labelled before AND after, so a renderer dropping either side
    # of either tier fails here (Sol final review, MINOR 2).
    lines = values["rows"].splitlines()
    for rid, before, after in (
        ("DA-001", "it holds", "it holds, mostly"),
        ("SUR-001", "old stand-in", "new stand-in"),
    ):
        block = lines[lines.index("- {} {}".format(rid.split("-")[0], rid)) :][:4]
        assert block[2:] == ["    - before: " + before, "    - after: " + after], block
    values, why = ab.amendment_brief.amendment_values(
        repo, _am_row(Adjudicates="DA-001")
    )
    assert why is None, why
    shown = re.findall(r"^- (\S+) (\S+)", values["rows"], re.M)
    assert shown == [("DA", "DA-001")], values["rows"]


# The label over a shown row's unmoved accepted cells and adjudicated links
# (WI-1149): every shown row the live registry carries is shown whole.
_UNMOVED = (
    "  - Unmoved accepted cells and links (with the cells above, the row's whole "
    "judged text):"
)


def test_a_need_is_shown_whole(tmp_path):
    """Implements: TC-161"""
    repo = _need_amendment_repo(tmp_path)
    values, why = ab.amendment_brief.amendment_values(
        repo, _am_row(Adjudicates="SN-001")
    )
    assert why is None, why
    assert values["rows"].splitlines() == [
        "- SN SN-001",
        "  - Need",
        "    - before: a team can use it",
        "    - after: a team can use the kit",
        _UNMOVED,
        "    - Acceptance: ac",
        "    - Priority: M",
        "    - Why: why",
    ], values["rows"]


def test_an_assumption_and_a_surrogate_are_shown_whole(tmp_path):
    """Implements: TC-161"""
    repo = _spine_repo(tmp_path)
    path = repo / "docs" / "requirements" / "assumptions.toml"
    path.write_text(
        _ASSUMPTION_TOML.format("it holds", "old stand-in"), encoding="utf-8"
    )
    baseline_snapshot.copy_live(repo, seed=True)
    path.write_text(
        _ASSUMPTION_TOML.format("it holds, mostly", "new stand-in"), encoding="utf-8"
    )
    values, why = ab.amendment_brief.amendment_values(
        repo, _am_row(Adjudicates="DA-001;SUR-001")
    )
    assert why is None, why
    lines = values["rows"].splitlines()
    assumption = lines[: lines.index("- SUR SUR-001")]
    assert assumption[4:] == [
        _UNMOVED,
        "    - EffectAt: B-001",
        "    - HoldsWhen: always",
        "    - Obstacle: never",
    ], values["rows"]
    surrogate = lines[lines.index("- SUR SUR-001") :]
    assert surrogate[4:] == [
        _UNMOVED,
        "    - Emulates: EXT-001",
        "    - Name: the stand-in",
    ], values["rows"]


def test_a_removed_row_is_shown_by_its_recorded_cells_alone(tmp_path):
    """Implements: TC-161"""
    for repo_of, kind, rid in (
        (_removed_tc_repo, "TC", "TC-002"),
        (_removed_da_repo, "DA", "DA-001"),
    ):
        (tmp_path / kind).mkdir()
        repo = repo_of(tmp_path / kind)
        values, why = ab.amendment_brief.amendment_values(
            repo, _am_row(Adjudicates=rid)
        )
        assert why is None, why
        block = _removal_block(values["rows"], kind, rid)
        assert "Unmoved" not in "\n".join(block), block
        for name, before, after in zip(block[1::3], block[2::3], block[3::3]):
            assert name.startswith("  - ") and before.startswith("    - before: ")
            assert after == _REMOVED_AFTER, block
        assert len(block) % 3 == 1, block


def test_the_held_aftermath_gives_each_verdict_its_own_arm(tmp_path):
    """LLR-167: on a held rung the aftermath tells a CLARITY verdict that the
    later act turn re-accepts it naming the verdict, and a MEANING verdict
    that it stops for the operator, never the other way round (WI-912).

    Implements: TC-161
    """
    repo = _need_amendment_repo(tmp_path)
    set_process_key(repo, "authority", "operator_accepts_through", "DevStg-Needs")
    values, why = ab.amendment_brief.amendment_values(
        repo, _am_row(Adjudicates="SN-001")
    )
    assert why is None, why
    clarity, meaning = values["aftermath"].split("A MEANING verdict on them", 1)
    assert "later act turn" in clarity and "naming this verdict" in clarity, clarity
    assert "the signature is the operator's" not in clarity, clarity
    assert "the signature is the operator's" in meaning, meaning
    assert "--verdict" not in meaning, meaning


# --- the row-text identity the amendment brief states and the binding keeps ---
#
# A held CLARITY re-acceptance is bound to the text its verdict judged: the
# brief states one `JUDGED-TEXT: <row> <digest>` line per row it shows, the
# binding records those identities at reservation, and the route's outcome
# rewrite keeps them.

_JUDGED = re.compile(r"^JUDGED-TEXT: (\S+) (\S+)$", re.M)


def _committed_digest(repo, rel, id_col, rid):
    """The accepted-text digest of row `rid` as committed at HEAD."""
    digest = acceptance_record.accepted_text_digest
    row = acceptance_record.rows_at(repo, "HEAD", rel, id_col)[rid]
    return digest(rel, id_col, row)


def test_the_amendment_brief_states_each_shown_rows_digest(tmp_path):
    """Implements: TC-398"""
    # A requirement-chain row, a need, an assumption and a surrogate, each
    # amended and committed, so the brief's digests are those of the rows the
    # rule will read; and a case removed, whose digest is its recorded copy's.
    # The rows are shown whole (WI-1149); their lines are the live rows'.
    repo = _spine_repo(tmp_path)
    req = repo / "docs" / "requirements"
    needs = req / "stakeholder-needs.toml"
    needs.write_text(_NEED_TOML.format("a team can use it"), encoding="utf-8")
    assumptions = req / "assumptions.toml"
    assumptions.write_text(
        _ASSUMPTION_TOML.format("it holds", "old stand-in"), encoding="utf-8"
    )
    tcs = repo / "docs" / "test" / "test-cases.csv"
    tcs.write_text(SPINE_TCS + _TC_002, encoding="utf-8")
    baseline_snapshot.copy_live(repo, seed=True)
    _amend(repo)
    needs.write_text(_NEED_TOML.format("a team can use the kit"), encoding="utf-8")
    assumptions.write_text(
        _ASSUMPTION_TOML.format("it holds, mostly", "new stand-in"), encoding="utf-8"
    )
    tcs.write_text(SPINE_TCS, encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "amend SR-001, SN-001, DA-001, SUR-001")
    rel_of = {
        "SR-001": ("docs/requirements/system-requirements.toml", "SR-ID"),
        "SN-001": ("docs/requirements/stakeholder-needs.toml", "SN-ID"),
        "DA-001": ("docs/requirements/assumptions.toml", "DA-ID"),
        "SUR-001": ("docs/requirements/assumptions.toml", "SUR-ID"),
    }
    expected = {rid: _committed_digest(repo, *at, rid) for rid, at in rel_of.items()}
    expected["TC-002"] = _recorded_digest(repo, TC_TOML, "TC-ID", "TC-002")
    values, why = ab.amendment_brief.amendment_values(
        repo, _am_row(Adjudicates=";".join(expected))
    )
    assert why is None, why
    lines = _JUDGED.findall(values.get("identity") or "")
    assert sorted(lines) == sorted(expected.items()), values.get("identity")


_PROMPT_IDS = {"SR-001": "sha256:0123456789abcdef", "SN-001": "sha256:fedcba9876543210"}
_PROMPT_LINES = "".join(
    "JUDGED-TEXT: {} {}\n".format(rid, digest) for rid, digest in _PROMPT_IDS.items()
)


def test_bind_pending_records_the_briefs_identities(tmp_path):
    """Implements: TC-398"""
    read = ksitting.read_identities
    amendment = tmp_path / "amendment.md"
    ab.bind_pending(amendment, "amendment", "the brief\n" + _PROMPT_LINES)
    text = (tmp_path / "amendment.md.requested").read_text(encoding="utf-8")
    assert read(text) == (_PROMPT_IDS, None), text
    # A combined prompt carries its lines inside its amendment section.
    combined = tmp_path / "combined.md"
    prompt = (
        "## amendment\n\n" + _PROMPT_LINES + "\n## first-acceptance\n\nrows\n\n"
        "SITTING: JUDGED kinds=amendment;first-acceptance\n"
    )
    assert ab.bind_pending(combined, "combined", prompt) == (
        "amendment",
        "first-acceptance",
    )
    text = (tmp_path / "combined.md.requested").read_text(encoding="utf-8")
    assert read(text) == (_PROMPT_IDS, None), text
    # A first-acceptance-only prompt shows no amended text, so it binds none.
    first = tmp_path / "first.md"
    ab.bind_pending(first, "first-acceptance", "the brief\n")
    text = (tmp_path / "first.md.requested").read_text(encoding="utf-8")
    assert "rows =" not in text, text


@pytest.mark.parametrize("call_ok", [True, False], ids=["recorded", "failed"])
def test_record_outcome_keeps_the_identity_cell(tmp_path, call_ok):
    """Implements: TC-398"""
    # Dropping the cell on the rewrite would refuse every held CLARITY act.
    write = ksitting.write_binding
    read = ksitting.read_identities
    repo = _repo(tmp_path)
    verdict = repo / "docs" / "reviews" / "v.md"
    verdict.parent.mkdir(parents=True)
    verdict.write_text(
        "- [CLARITY] SR-001 Requirement -> a -> a -> same\n\nVERDICT: CLARITY rows=1\n",
        encoding="utf-8",
    )
    write(verdict, "amendment", ("amendment",), "pending", identities=_PROMPT_IDS)
    outcome, _why = ab.record_outcome(repo, verdict, "amendment", None, call_ok, "001")
    assert outcome == ("recorded" if call_ok else "failed")
    text = (repo / "docs" / "reviews" / "v.md.requested").read_text(encoding="utf-8")
    assert ksitting.read_requested(text)[2] == outcome, text
    assert read(text) == (_PROMPT_IDS, None), text


def test_the_amendment_brief_reanchors_CLARITY_rows_and_keeps_the_sibling_hold():
    # OI-100 gap 0: followed literally, "a CLARITY verdict owes nothing further"
    # left the row drifted from its anchor for good. Gap 3 stays: one MEANING
    # row holds its CLARITY siblings in the same registry until the operator signs.
    template = (
        SCRIPTS.parent / "prompts" / "adjudicate-amendment.template.md"
    ).read_text(encoding="utf-8")
    body = template.split("-->", 1)[1]
    assert "owes nothing further" not in body
    assert "CLARITY" in body and "[MEANING+BLESS]" in body
    assert "--reaccepts" not in body
    assert "same sitting" in body
    assert "first draft" in body


# --- the amendment brief's scope and its per-registry anchor -----------------
#
# The same widening WI-572 closed for the first-acceptance arm, found live in this
# one: `reaccept_model` is REPO-WIDE, so an amendment row minted for one row
# rendered every drifted accepted row in the tree, and three adjudications that
# each named one row were each handed the same twenty.

_SR_002 = (
    "SR-002,Subtracts,SN-001,The system shall subtract.,arithmetic,the "
    "difference is right,Must,Test,Accepted,P1,core\n"
)
SR_TOML = "docs/requirements/system-requirements.toml"
TC_TOML = "docs/test/test-cases.toml"


def _rev_short(repo):
    return _git(repo, "rev-parse", "--short", "HEAD")


def _two_drift_repo(tmp_path):
    """An accepted two-SR spine where an EARLIER merge's amendment to SR-002 is
    still unadjudicated when THIS merge amends SR-001. `(repo, before, after)`,
    `before..after` being this merge's delta."""
    repo = _spine_repo(tmp_path)
    srs = repo / "docs" / "requirements" / "system-requirements.csv"
    srs.write_text(srs.read_text(encoding="utf-8") + _SR_002, encoding="utf-8")
    baseline_snapshot.copy_live(repo, seed=True)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "the accepted spine")
    srs.write_text(
        srs.read_text(encoding="utf-8").replace(
            "The system shall subtract.", "The system shall subtract and round."
        ),
        encoding="utf-8",
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "an earlier merge amends SR-002")
    before = _git(repo, "rev-parse", "HEAD")
    _amend(repo)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "this merge amends SR-001")
    return repo, before, _git(repo, "rev-parse", "HEAD")


def test_a_one_row_amendment_mint_renders_that_row_alone(tmp_path):
    # The mint writes the rows it routes as the row's scope, and the brief
    # renders the drift INSIDE that scope only. Driven through the real mint
    # (`_amendment_drafts` over a two-commit delta, then `_draft_row`, the shape
    # `_mint` writes) rather than a hand-built row, so the cell the brief reads
    # is the cell the mint produced.
    repo, before, after = _two_drift_repo(tmp_path)
    drafts, refusal = intake._amendment_drafts(repo, before, after)
    assert refusal is None, refusal
    assert len(drafts) == 1
    assert drafts[0]["adjudicates"] == ["SR-001"]
    row = intake._draft_row("WI-301", drafts[0])
    assert row["Adjudicates"] == "SR-001"
    values, why = ab.amendment_brief.amendment_values(repo, row)
    assert why is None, why
    assert re.findall(r"^- (?:SR|LLR|TC) (\S+)", values["rows"], re.M) == ["SR-001"]
    assert "refuse floats" in values["rows"]
    assert "subtract and round" not in values["rows"]
    # The premise, or the assertion above is vacuous: SR-002 really has drifted
    # from its copy, so a scope naming it renders it.
    wide, why = ab.amendment_brief.amendment_values(
        repo, dict(row, Adjudicates="SR-001;SR-002")
    )
    assert why is None, why
    assert "subtract and round" in wide["rows"]


def test_an_amendment_row_with_no_declared_scope_is_REFUSED_not_widened(tmp_path):
    # `first_acceptance_values`' WI-572 rule, applied to this arm: an empty cell
    # is an unstated boundary, and reading it as "every drifted row in the tree"
    # is the widening itself. So it fails toward the operator, naming the cell.
    repo = _amendment_repo(tmp_path)
    values, why = ab.amendment_brief.amendment_values(repo, _am_row(Adjudicates=""))
    assert values is None
    assert "declares no `Adjudicates` scope" in why, why
    text, why = ab.compose(repo, _am_row(Adjudicates=""), repo / "docs/reviews/v.md")
    assert text is None and "Adjudicates" in why


def test_an_amendment_scope_that_no_longer_differs_REFUSES_by_naming_it(tmp_path):
    """Implements: TC-664"""
    # The scope BOUNDS the question and the live model ANSWERS it. The case that
    # matters is a scoped row that STILL EXISTS, accepted, and has been settled
    # since the mint (re-anchored, or its amendment reverted) while ANOTHER row,
    # outside the scope, still drifts: the repo-wide model is not empty, so only
    # the intersection can tell that this act's question has no subject left.
    # The refusal names the scope, so an operator can tell "already ruled" from "the
    # mint and the tree disagree".
    repo = _spine_repo(tmp_path)
    srs = repo / "docs" / "requirements" / "system-requirements.csv"
    srs.write_text(srs.read_text(encoding="utf-8") + _SR_002, encoding="utf-8")
    baseline_snapshot.copy_live(repo, seed=True)
    srs.write_text(
        srs.read_text(encoding="utf-8").replace(
            "The system shall subtract.", "The system shall subtract and round."
        ),
        encoding="utf-8",
    )
    # The premises, or the refusal below proves nothing: the scoped SR-001 is
    # present, accepted and byte-identical to its recorded copy...
    copy = baseline_snapshot.snapshot_root(repo) / (
        "docs/requirements/system-requirements.csv"
    )

    def sr_001(path):
        return next(
            line
            for line in path.read_text(encoding="utf-8").splitlines()
            if line.startswith("SR-001,")
        )

    assert sr_001(srs) == sr_001(copy) and ",Accepted," in sr_001(srs)
    # ...and the drift OUTSIDE the scope is real: a scope naming it renders it.
    outside, why = ab.amendment_brief.amendment_values(
        repo, _am_row(Adjudicates="SR-002")
    )
    assert why is None, why
    assert "subtract and round" in outside["rows"]

    values, why = ab.amendment_brief.amendment_values(
        repo, _am_row(Adjudicates="SR-001")
    )
    assert values is None
    assert "(SR-001)" in why and "differs from its" in why, why
    assert "SR-002" not in why, why
    # A scope naming a row neither the live registry nor its recorded copy
    # holds refuses too, naming it.
    values, why = ab.amendment_brief.amendment_values(
        repo, _am_row(Adjudicates="SR-404")
    )
    assert values is None and "(SR-404)" in why, why


# --- a scoped row the lane removed is briefed as a removal ----------------------
#
# A row the recorded copy holds accepted and the live registry no longer
# carries is a retirement the sitting rules: its accepted cells are the
# `before`, the removal is the `after`, and its tier is counted like a drifted
# row's. A scope token naming a row in neither home refuses by name.

_TC_002 = (
    "TC-002,LLR-001,unit,run the subtraction check,fast,the difference is right,"
    "yes,tests/test_demo.py::test_sub,Accepted,P1\n"
)
_REMOVED_AFTER = "    - after: ({})".format(baseline_snapshot.ROW_REMOVED)


def _removed_tc_repo(tmp_path):
    """The demo spine plus an accepted TC-002, seeded, then TC-002 deleted
    from the live registry: a retirement in a chained tier."""
    repo = _spine_repo(tmp_path)
    tcs = repo / "docs" / "test" / "test-cases.csv"
    tcs.write_text(tcs.read_text(encoding="utf-8") + _TC_002, encoding="utf-8")
    baseline_snapshot.copy_live(repo, seed=True)
    tcs.write_text(SPINE_TCS, encoding="utf-8")
    return repo


def _removed_da_repo(tmp_path):
    """The demo spine plus an accepted DA-001 and SUR-001, seeded, then DA-001
    deleted from the live registry: a retirement in an unchained tier."""
    repo = _spine_repo(tmp_path)
    path = repo / "docs" / "requirements" / "assumptions.toml"
    path.write_text(_ASSUMPTION_TOML.format("it holds", "stand-in"), encoding="utf-8")
    baseline_snapshot.copy_live(repo, seed=True)
    path.write_text(
        _ASSUMPTION_TOML.format("x", "stand-in").split("\n\n", 1)[1], encoding="utf-8"
    )
    return repo


def _recorded_digest(repo, rel, id_col, rid):
    """The accepted-text digest of row `rid` as its recorded copy holds it."""
    recorded = baseline_snapshot.rows_for(baseline_snapshot.load_all(repo), rel, id_col)
    return acceptance_record.accepted_text_digest(rel, id_col, recorded[rid])


def _removal_block(rows, kind, rid):
    """The rendered block of removed row `rid`: its header line onward."""
    lines = rows.splitlines()
    head = "- {} {} ({})".format(kind, rid, baseline_snapshot.ROW_REMOVED)
    assert head in lines, rows
    return lines[lines.index(head) :]


def test_a_removed_scoped_tc_is_briefed_as_a_removal(tmp_path):
    """Implements: TC-161"""
    repo = _removed_tc_repo(tmp_path)
    values, why = ab.amendment_brief.amendment_values(
        repo, _am_row(Adjudicates="TC-002")
    )
    assert why is None, why
    block = _removal_block(values["rows"], "TC", "TC-002")
    assert "    - before: the difference is right" in block, block
    assert block.count(_REMOVED_AFTER) == len([b for b in block if "before:" in b])
    assert TC_TOML in values["baseline"], values["baseline"]
    assert "THE DIAL FOR THIS ROW: the TC tier(s)" in values["aftermath"]
    digest = _recorded_digest(repo, TC_TOML, "TC-ID", "TC-002")
    assert _JUDGED.findall(values["identity"]) == [("TC-002", digest)]


def test_a_removed_scoped_assumption_is_briefed_as_a_removal(tmp_path):
    """Implements: TC-161"""
    repo = _removed_da_repo(tmp_path)
    values, why = ab.amendment_brief.amendment_values(
        repo, _am_row(Adjudicates="DA-001")
    )
    assert why is None, why
    block = _removal_block(values["rows"], "DA", "DA-001")
    assert "    - before: it holds" in block, block
    assert _REMOVED_AFTER in block, block
    assert "docs/requirements/assumptions.toml" in values["baseline"]
    rel = "docs/requirements/assumptions.toml"
    digest = _recorded_digest(repo, rel, "DA-ID", "DA-001")
    assert _JUDGED.findall(values["identity"]) == [("DA-001", digest)]


@pytest.mark.parametrize(
    "repo_of, kind, rid",
    [(_removed_tc_repo, "TC", "TC-002"), (_removed_da_repo, "DA", "DA-001")],
    ids=["chained", "unchained"],
)
def test_a_combined_sitting_briefs_a_removed_scoped_row(tmp_path, repo_of, kind, rid):
    """Implements: TC-161"""
    repo = repo_of(tmp_path)
    row = _am_row(Brief="combined", Adjudicates="amendment:" + rid)
    text = _composed(repo, row)
    _removal_block(text, kind, rid)
    assert _REMOVED_AFTER in text, text
    assert rid in ab.requested_identities(text), text


def test_a_scope_token_in_neither_home_refuses_naming_it(tmp_path):
    """Implements: TC-161"""
    repo = _removed_tc_repo(tmp_path)
    values, why = ab.amendment_brief.amendment_values(
        repo, _am_row(Adjudicates="TC-002;TC-404")
    )
    assert values is None
    assert "(TC-404)" in why and "neither" in why, why
    assert "TC-002" not in why, why


def test_a_present_undrifted_scoped_row_is_named_not_shown_beside_a_removal(
    tmp_path,
):
    """Implements: TC-161"""
    repo = _removed_tc_repo(tmp_path)
    values, why = ab.amendment_brief.amendment_values(
        repo, _am_row(Adjudicates="SR-001;TC-002")
    )
    assert why is None, why
    shown = re.findall(r"^- (\S+) (\S+)", values["rows"], re.M)
    assert shown == [("TC", "TC-002")], values["rows"]
    assert [rid for rid, _d in _JUDGED.findall(values["identity"])] == ["TC-002"]
    # Not shown is not dropped unnamed (WI-1069): the scope names SR-001.
    last = values["rows"].splitlines()[-1]
    assert last == (
        "Scoped, nothing to judge (not shown; rule no line for them): SR-001."
    ), values["rows"]


def test_an_amended_row_under_two_SRs_is_rendered_once(tmp_path):
    # `reaccept_model` groups by owning SR, so a row with two parents sits in
    # two entries. Rendered per entry, a one-row mint showed its row twice and
    # the verdict's `rows=N` could not be counted against the brief.
    repo = _spine_repo(tmp_path)
    req = repo / "docs" / "requirements"
    srs = req / "system-requirements.csv"
    srs.write_text(srs.read_text(encoding="utf-8") + _SR_002, encoding="utf-8")
    llrs = req / "low-level-requirements.csv"
    llrs.write_text(
        llrs.read_text(encoding="utf-8").replace(
            "LLR-001,SR-001,", "LLR-001,SR-001;SR-002,"
        ),
        encoding="utf-8",
    )
    baseline_snapshot.copy_live(repo, seed=True)
    llrs.write_text(
        llrs.read_text(encoding="utf-8").replace(
            "add() returns a + b.", "add() returns a + b and refuses floats."
        ),
        encoding="utf-8",
    )
    values, why = ab.amendment_brief.amendment_values(
        repo, _am_row(Adjudicates="LLR-001")
    )
    assert why is None, why
    headers = re.findall(r"^- (?:SR|LLR|TC) .*$", values["rows"], re.M)
    assert len(headers) == 1, values["rows"]
    # ...and the one line still says which chains it hangs under.
    assert "SR-001" in headers[0] and "SR-002" in headers[0], headers
    assert values["rows"].count("refuses floats") == 1


def test_the_amendment_anchor_names_each_shown_registrys_own_copy(tmp_path):
    # The stamp named the newest write ANYWHERE in the snapshot directory, so a
    # judge ruling on a requirement was told the requirements text was blessed
    # at a commit that copied a different registry. Measured live: cde260dd,
    # which copied the needs file alone, stood for rows last copied at
    # 27a30842 and 2e1197fd.
    repo = _spine_repo(tmp_path)
    baseline_snapshot.copy_live(repo, seed=True)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "the seeding signature")
    seeded = _rev_short(repo)
    # A later act re-copies the TEST-CASE registry only (a traced move, so the
    # copy is refused nothing), and it is now the newest write in the directory.
    tcs = repo / "docs" / "test" / "test-cases.csv"
    tcs.write_text(
        tcs.read_text(encoding="utf-8").replace(",Accepted,P1", ",Accepted,P2"),
        encoding="utf-8",
    )
    baseline_snapshot.copy_live(repo, accepts={TC_TOML: "WI-9"})
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "a later act copies the TC registry")
    tc_copy = _rev_short(repo)
    # Scoped drift in BOTH tiers at once: an accepted SR cell and an accepted TC
    # cell, whose copies were written at the two different commits above.
    _amend(repo)
    tcs.write_text(
        tcs.read_text(encoding="utf-8").replace(
            ",run pytest,", ",run pytest verbosely,"
        ),
        encoding="utf-8",
    )
    # The premise: the directory-wide stamp is the TC write, which is what the
    # brief used to name for every row, the SR row included.
    assert seeded != tc_copy
    assert baseline_snapshot.stamp(repo)[0] == tc_copy
    row = _am_row(Adjudicates="SR-001;TC-001")
    text, why = ab.compose(repo, row, repo / "docs/reviews/v.md")
    assert why is None, why
    # Both rows really are shown, one from each tier...
    assert "refuse floats" in text and "run pytest verbosely" in text
    # ...and the anchor line pairs EACH shown registry with ITS copy's commit,
    # and names nothing else. A brief stamping every registry with one copy's
    # commit, whichever copy, fails this.
    anchors = dict(re.findall(r"^  - (\S+): copied \S+ \(commit (\w+)\)$", text, re.M))
    assert anchors == {SR_TOML: seeded, TC_TOML: tc_copy}, text
    assert "not the change under judgement" in text


def test_stamp_reads_one_registrys_copy_under_every_carrier(tmp_path):
    # `stamp(root, registry)` asks git for the last commit that wrote the
    # registry's copy under ANY carrier: the spine pair (`.toml`, `.csv`) and
    # the needs registry's markdown-era `.md`. The fixtures above snapshot a
    # CSV-backed spine, so the other two are driven here directly — the stamp
    # is a read of git history and nothing else, so writing the copies by hand
    # is exactly the input it sees.
    repo = _repo(tmp_path)
    snap = repo / baseline_snapshot.SNAPSHOT_DIR
    req = snap / "docs" / "requirements"
    req.mkdir(parents=True)

    def commit(message):
        _git(repo, "add", "-A")
        _git(repo, "commit", "-q", "-m", message)
        return _rev_short(repo)

    (req / "system-requirements.csv").write_text(SPINE_SRS, encoding="utf-8")
    commit("a CSV-era copy of the requirements")
    (req / "system-requirements.csv").unlink()
    (req / "system-requirements.toml").write_text("# cut over\n", encoding="utf-8")
    commit("the carrier cutover")
    # A later refresh that touches the TOML copy alone: a reader looking only
    # under the old carrier would stop at the cutover.
    (req / "system-requirements.toml").write_text("# refreshed\n", encoding="utf-8")
    toml_copy = commit("a TOML-carrier refresh")
    (req / "stakeholder-needs.md").write_text("# Needs\n", encoding="utf-8")
    md_copy = commit("a markdown-era copy of the needs")
    (snap / "README.md").write_text("stamp\n", encoding="utf-8")
    newest = commit("a directory-level write naming no registry")

    assert baseline_snapshot.stamp(repo)[0] == newest
    rev, date = baseline_snapshot.stamp(repo, SR_TOML)
    assert rev == toml_copy and date
    # The live needs registry is TOML today; its copy is still the `.md` one,
    # and either spelling of the registry finds it.
    needs = "docs/requirements/stakeholder-needs"
    assert baseline_snapshot.stamp(repo, needs + ".toml")[0] == md_copy
    assert baseline_snapshot.stamp(repo, needs + ".md")[0] == md_copy
    # A registry with no copy at all degrades to the empty stamp, never another
    # registry's commit.
    assert baseline_snapshot.stamp(repo, TC_TOML) == ("", "")


# --- the first-acceptance brief (operator ruling 2026-09-01) -----------------------


def _first_acceptance_repo(tmp_path):
    """A repo whose lane left a `Drafted` LLR under an `Accepted` SR — the exact
    population the ruling hands to the adjudicator, and the one no drift arm can
    see: a row below acceptance has made no claim to fall from.

    THE DIAL IS DECLARED, and it has to be. This arm exists only for rungs the
    declared gate authority has RELEASED; with no `docs/process.toml` the dial
    falls back to the shipped `DevStg-Release`, which holds every rung, so an
    undeclared fixture is not this arm's scenario at all — it is the operator's.
    That omission is what let the first cut ship a brief with no dial filter and
    a passing test beside it (WI-572 REVIEW-A).

    AND THE SCOPE IS DECLARED, for the same class of reason. The mint writes the
    rows it handed over into `Adjudicates`; a fixture that omitted the cell would
    exercise a row `intake` cannot produce, and the assembler now refuses one."""
    repo = _spine_repo(tmp_path)
    set_process_key(repo, "authority", "operator_accepts_through", "DevStg-Needs")
    baseline_snapshot.copy_live(repo, seed=True)
    llrs = repo / "docs" / "requirements" / "low-level-requirements.csv"
    llrs.write_text(
        llrs.read_text(encoding="utf-8").replace("TC-001,Accepted,", "TC-001,Drafted,"),
        encoding="utf-8",
    )
    _write_rows(
        repo,
        [
            {
                "WI-ID": "WI-301",
                "Title": "adjudicate: LLR-001 - await a FIRST ACCEPTANCE",
                "SafetyClass": "adjudication",
                "Brief": "first-acceptance",
                "Adjudicates": "LLR-001",
                "SpecRef": "docs/requirements/low-level-requirements.toml",
            }
        ],
    )
    return repo


# The adjudication row as `intake` mints it — brief AND scope, because the
# assembler needs both and a bare `{"Brief": ...}` dict is a row this mint
# cannot produce.
def _fa_row(**over):
    row = {"WI-ID": "WI-301", "Brief": "first-acceptance", "Adjudicates": "LLR-001"}
    row.update(over)
    return row


def test_the_first_acceptance_brief_carries_the_WHOLE_CHAIN(tmp_path):
    """Implements: TC-664"""
    # The operator's CONTEXT reason, mechanized: accepting a row means holding its
    # whole chain — the parent SR, the sibling LLRs, the tests — which is the
    # thing one work item does not hold and is therefore why the act is the
    # adjudicator's. So the brief must show the chain, not the changed cells.
    repo = _first_acceptance_repo(tmp_path)
    values, why = ab.first_acceptance_values(repo, _fa_row())
    assert why is None, why
    chain = values["chain"]
    assert "SR-001" in chain and "LLR-001" in chain and "TC-001" in chain
    # The row awaiting the act is MARKED as such — a chain rendered without
    # saying which rows are the question reads as a report, not a brief.
    assert "LLR-001 [AWAITING FIRST ACCEPTANCE]" in chain
    assert "SR-001 [accepted]" in chain
    # The act's `--accepts` argument is no longer this brief's: the act turn
    # derives it from the committed verdict (WI-912).
    # The SRs it marks as this session's are reported beside the slots, under
    # a key the composer takes out before the fill.
    assert set(values) == {
        "chain",
        "baseline",
        "questions",
        plan_briefs.HAT_PARENTS,
    }
    assert baseline_snapshot.SNAPSHOT_DIR in values["baseline"]

    # ...and the whole brief composes with NO hole. Strict fill makes the
    # template's slots and this assembler's keys ONE contract, so a slot added
    # to either side without the other refuses instead of shipping a judge a
    # prompt with `{chain}` still in it.
    text, why = ab.compose(repo, _fa_row(), repo / "docs/reviews/v.md")
    assert why is None, why
    assert re.findall(r"\{[a-z_]+\}", text) == []
    assert "You are an INDEPENDENT adjudicator" in text
    assert "OUTCOME: ACCEPT|RETURN rows=N" in text
    # The sitting ends at its committed verdict; the act is a later turn
    # (WI-912), so the judging brief orders no flip and no copy.
    assert "intake.py snapshot" not in text


def test_the_first_acceptance_anchor_names_the_copied_registrys_own_copy(tmp_path):
    """Implements: TC-271"""
    # The first-acceptance brief named the directory's newest write as the record
    # the act moves, whichever registry that write copied. It names, for each
    # registry the act copies, the commit that last wrote THAT copy.
    repo = _first_acceptance_repo(tmp_path)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "the seeding signature")
    seeded = _rev_short(repo)
    tcs = repo / "docs" / "test" / "test-cases.csv"
    tcs.write_text(
        tcs.read_text(encoding="utf-8").replace(",Accepted,P1", ",Accepted,P2"),
        encoding="utf-8",
    )
    baseline_snapshot.copy_live(repo, accepts={TC_TOML: "WI-9"})
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "a later act copies the TC registry")
    assert baseline_snapshot.stamp(repo)[0] != seeded
    values, why = ab.first_acceptance_values(repo, _fa_row())
    assert why is None, why
    anchors = dict(
        re.findall(
            r"^  - (\S+): copied \S+ \(commit (\w+)\)$", values["baseline"], re.M
        )
    )
    assert anchors == {"docs/requirements/low-level-requirements.toml": seeded}, values[
        "baseline"
    ]


def _composed_judging_brief(tmp_path, case):
    """A judging brief as the coordinator's checkpoint composes it."""
    if case == "first-acceptance":
        repo, row = _first_acceptance_repo(tmp_path), _fa_row()
    else:
        repo = _amendment_repo(tmp_path)
        dial = "DevStg-Release" if case == "amendment-held" else "DevStg-Needs"
        set_process_key(repo, "authority", "operator_accepts_through", dial)
        row = _am_row()
        if case == "combined":
            row = _am_row(Brief="combined", Adjudicates="amendment:SR-001")
    text, why = ab.compose(repo, row, repo / "docs/reviews/v.md")
    assert why is None, why
    return text


@pytest.mark.parametrize(
    "case", ["first-acceptance", "amendment-released", "amendment-held", "combined"]
)
def test_no_judging_brief_orders_an_act(tmp_path, case):
    """Implements: TC-161"""
    # WI-912 (revisions 32 and 36): a sitting ends at its committed verdict,
    # and its act is a later turn taken from that verdict. So no composed
    # judging brief tells its session to flip a Status, take the copy, or
    # re-accept by itself; each says the act is a later turn.
    text = _composed_judging_brief(tmp_path, case)
    assert "intake.py snapshot" not in text
    assert "BY YOU" not in text
    assert "from `Drafted` to `Accepted`" not in text
    assert "later act turn" in text


def test_the_first_acceptance_brief_REFUSES_once_the_rows_are_ruled(tmp_path):
    """Implements: TC-664"""
    # Rule 2, and `evidence_gap_values`' live-recompute rule applied to this arm: the
    # row is minted at a merge and claimed later, so by composition time another
    # act may have accepted or withdrawn every row it was minted for. A brief
    # built from the mint's remembered listing would ask the judge to rule on a
    # world that no longer exists; an emptied population refuses instead.
    repo = _first_acceptance_repo(tmp_path)
    llrs = repo / "docs" / "requirements" / "low-level-requirements.csv"
    llrs.write_text(
        llrs.read_text(encoding="utf-8").replace("TC-001,Drafted,", "TC-001,Accepted,"),
        encoding="utf-8",
    )
    baseline_snapshot.copy_live(repo, seed=True)  # the act's own anchor moved too
    values, why = ab.first_acceptance_values(repo, _fa_row())
    assert values is None
    assert "still awaiting a first acceptance" in why, why
    assert "(LLR-001)" in why, why  # the refusal names the scope


def test_the_first_acceptance_brief_never_hands_the_judge_a_HELD_row(tmp_path):
    # WI-572 REVIEW-A, the MAJOR finding. The mint filters the population by the
    # dial (`intake._released_drafted_rows`); this assembler RE-RESOLVES it live
    # from `reaccept_model`, which is dial-blind by design — and the first cut
    # did not put the filter back. Under a MIXED dial that is not a cosmetic
    # gap: the brief rendered a held `Drafted` SR beside a released `Drafted`
    # LLR, marked both as awaiting the act, and derived a `--accepts` argument
    # naming BOTH registries — a prompt instructing an adjudicator to perform a
    # signature the operator owes. The filter now lives in ONE table both ends read.
    repo = _first_acceptance_repo(tmp_path)
    srs = repo / "docs" / "requirements" / "system-requirements.csv"
    srs.write_text(
        srs.read_text(encoding="utf-8").replace(
            ",Accepted,P1,core", ",Drafted,P1,core"
        ),
        encoding="utf-8",
    )
    # `DevStg-Reqs` holds the SR tier for the operator and releases the LLR tier
    # below it — the exact mixed dial the finding names. The scope names BOTH
    # rows, which is the honest shape of this scenario: the mint filtered by the
    # dial it saw (`DevStg-Needs`, releasing both), and the operator TIGHTENED it
    # afterwards. The dial is therefore re-checked at composition as well as at
    # the mint — a scope check alone would have handed over the SR.
    set_process_key(repo, "authority", "operator_accepts_through", "DevStg-Reqs")
    row = _fa_row(Adjudicates="SR-001;LLR-001")
    values, why = ab.first_acceptance_values(repo, row)
    assert why is None, why

    # Both halves. The held row is SHOWN — it is the chain, and holding the
    # chain is the whole reason this act is the adjudicator's — but it is shown
    # as the operator's...
    assert (
        "SR-001 [AWAITING FIRST ACCEPTANCE - HELD FOR THE OPERATOR" in values["chain"]
    )
    assert "LLR-001 [AWAITING FIRST ACCEPTANCE]" in values["chain"]
    text, why = ab.compose(repo, row, repo / "docs/reviews/v.md")
    assert why is None, why
    assert (
        "Only a row marked `[AWAITING FIRST ACCEPTANCE]` may be ruled `ACCEPT`" in text
    )

    # And when the dial holds EVERY rung — the kit's shipped default, so this is
    # what an adopter who has declared nothing gets — the arm has no question at
    # all and REFUSES, rather than composing the operator's sitting as a session's
    # to-do list.
    set_process_key(repo, "authority", "operator_accepts_through", "DevStg-Release")
    values, why = ab.first_acceptance_values(repo, row)
    assert values is None
    assert "HOLDS for an operator" in why, why


def test_the_first_acceptance_act_cannot_widen_past_the_rows_the_merge_handed_over(
    tmp_path,
):
    # WI-572 REVIEW-A round 4, the MAJOR finding. The assembler re-derives its
    # population LIVE from `trace.reaccept_model`, which walks EVERY SR in the
    # repo — so with nothing to intersect against, a merge that staged ONE
    # `Drafted` LLR minted a row whose brief then told its session it held the
    # acceptance authority for the whole repo's `Drafted` backlog, and derived a
    # `--accepts` argument naming every registry those rows live in. That
    # contradicts the doctrine ("over the `Drafted` rows the lane handed over")
    # and the operator's concurrency reason for moving the act to trunk: the
    # acceptance snapshot must not move across a workstream.
    repo = _first_acceptance_repo(tmp_path)
    req = repo / "docs" / "requirements"
    # Two other lanes' rows, both `Drafted` on released rungs, neither in this
    # act's scope. LLR-003 sits in the SAME chain this act must render (so the
    # brief has to label it, not hide it); SR-002's chain is entirely somebody
    # else's (so the brief must not render it at all).
    llrs = req / "low-level-requirements.csv"
    llrs.write_text(
        llrs.read_text(encoding="utf-8")
        + "LLR-003,SR-001,carry impl,src/demo.py,carry,carry() handles overflow.,,"
        "Drafted,,P1\n"
        + "LLR-002,SR-002,sub impl,src/demo.py,sub,sub() returns a - b.,,Drafted,,P1\n",
        encoding="utf-8",
    )
    srs = req / "system-requirements.csv"
    srs.write_text(
        srs.read_text(encoding="utf-8")
        + "SR-002,Subtracts,SN-001,The system shall subtract.,arithmetic,the "
        "difference is right,Must,Test,Drafted,P1,core\n",
        encoding="utf-8",
    )

    values, why = ab.first_acceptance_values(repo, _fa_row())
    assert why is None, why
    chain = values["chain"]
    # The scoped row is still the question, and it is the ONLY one.
    assert "LLR-001 [AWAITING FIRST ACCEPTANCE]\n" in chain + "\n"
    assert chain.count("[AWAITING FIRST ACCEPTANCE]") == 1, chain
    # The sibling in the same chain is SHOWN — it is evidence — and labelled with
    # the reason that is actually true of it. Saying "HELD FOR THE OPERATOR" here
    # would tell the session to wait on a signature nobody owes.
    assert "LLR-003 [AWAITING FIRST ACCEPTANCE - OUTSIDE THIS ACT'S SCOPE" in chain
    # The unrelated chain is dropped WHOLE: it is not this act's question and it
    # is not this act's evidence either.
    for rid in ("SR-002", "LLR-002"):
        assert rid not in chain, chain


def test_an_adjudication_with_no_declared_scope_is_REFUSED_not_widened(tmp_path):
    # The unstated boundary. An empty `Adjudicates` cell cannot be read as
    # "every `Drafted` row in the repo" — that IS the widening — so it fails
    # toward the operator (rule 3) and the reason names the cell.
    repo = _first_acceptance_repo(tmp_path)
    values, why = ab.first_acceptance_values(repo, _fa_row(Adjudicates=""))
    assert values is None
    assert "declares no `Adjudicates` scope" in why, why
    # ...and the caller HOLDS it rather than composing a partial brief.
    text, why = ab.compose(repo, _fa_row(Adjudicates=""), repo / "docs/reviews/v.md")
    assert text is None and "Adjudicates" in why


def test_a_scope_whose_rows_are_all_settled_REFUSES_by_naming_them(tmp_path):
    # The second-order harm of the widening: merge B's adjudication, minted
    # while merge A's was still queued, used to find "no spine row awaits a
    # first acceptance any more" — one repo-wide sentence for three different
    # states. The refusal now names WHICH filter emptied the population, because
    # "ruled on already" (drop the row), "the operator holds the rung" (sign it)
    # and "the scope names rows this spine no longer has" (the mint and the tree
    # disagree) take three different actions.
    repo = _first_acceptance_repo(tmp_path)
    values, why = ab.first_acceptance_values(repo, _fa_row(Adjudicates="LLR-404"))
    assert values is None
    assert "LLR-404" in why, why
    assert "no longer has a subject" in why, why


def test_the_first_acceptance_brief_is_ROUTED_and_demands_its_own_verdict(tmp_path):
    # The seam, both halves. The brief has an assembler (so a row declaring it
    # is DISPATCHED, not held for an operator), and its verdict grammar is its own:
    # the amendment arm's MEANING/CLARITY cannot answer "accept or return", and
    # a checker still expecting the old enum is exactly the drift the table
    # prevents.
    assert "first-acceptance" in ab.ROUTED
    assert ab.VERDICT_GRAMMAR["first-acceptance"] == (
        "OUTCOME",
        ("ACCEPT", "RETURN"),
        ("rows",),
    )
    verdict = tmp_path / "v.md"
    verdict.write_text("OUTCOME: MEANING rows=1\n", encoding="utf-8")
    assert "not one of ACCEPT|RETURN" in ab.verdict_refusal("first-acceptance", verdict)
    verdict.write_text(
        "- [ACCEPT] SR-001 -> a -> b -> ready\n- [ACCEPT] TC-001 -> a -> b -> ready\n"
        "OUTCOME: ACCEPT rows=2\n",
        encoding="utf-8",
    )
    assert ab.verdict_refusal("first-acceptance", verdict) is None


def test_an_adjudication_row_declaring_no_brief_still_builds(tmp_path):
    """The complement, and the reason the hold keys on the DECLARATION rather
    than on `adjudicating()`: a clean-close spot check and a report-less
    cancellation are adjudication classes the kit has never authored a brief
    for. Holding those would page an operator for routine work, and their empty
    `brief` cell is an honest statement rather than an unhonoured claim."""
    repo = _disposition_repo(tmp_path, with_report=False)
    spec = next((repo / "docs" / "work").rglob("WI-301-*.md"))
    spec.write_text(
        spec.read_text(encoding="utf-8").replace('brief = "disposition"\n', ""),
        encoding="utf-8",
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "registry")
    proc, prompts = _session(tmp_path, repo, "WI-301", "unused")
    assert proc.returncode == agent_loop.EXIT_DONE, proc.stdout + proc.stderr
    assert "INDEPENDENT adjudicator" not in prompts
    assert "- WI: WI-301 —" in prompts


# --- the ADJUDICATE validation arm (the verdict is the deliverable) -----------


@pytest.mark.parametrize(
    "brief,line",
    [
        ("disposition", "OUTCOME: PARTIAL successors=1"),
        ("evidence-gap", "OUTCOME: DRAFTED cases=2 drafts=1"),
        (
            "amendment",
            "- [MEANING] SR-1 Requirement -> a -> b -> moved\n"
            "- [CLARITY] SR-2 Requirement -> a -> a -> same\n"
            "- [MEANING+BLESS] LLR-1 Detail -> a -> b -> moved\n"
            "VERDICT: MEANING rows=3",
        ),
        ("consolidate", "OUTCOME: QUEUE-WITH-EDGE needs=WI-009 absorbs=-"),
        ("consolidate", "OUTCOME: CONSOLIDATE needs=- absorbs=WI-1;WI-2"),
    ],
)
def test_a_well_formed_typed_line_is_read_for_every_brief(tmp_path, brief, line):
    """The grammar lives beside the assemblers because the brief and the verdict
    it demands are ONE contract — a template whose enum moved and a checker that
    did not is the drift this table prevents. Four of the five routed briefs
    are covered here; the first-acceptance grammar is pinned beside its own arm
    above. `consolidate` appears twice because both of its counters are
    required on EVERY alternative, not only on the one that uses them."""
    path = tmp_path / "v.md"
    path.write_text("- [MINOR] a finding -> why -> the change\n" + line + "\n")
    assert ab.verdict_refusal(brief, path) is None


@pytest.mark.parametrize(
    "line,expect",
    [
        (None, "no verdict was written"),
        ("the lane did fine, I think", "no `OUTCOME:` machine line"),
        ("OUTCOME: LOOKS-OK successors=1", "not one of"),
        ("OUTCOME: PARTIAL", "omits successors"),
    ],
)
def test_an_unusable_verdict_is_refused_and_says_which_way(tmp_path, line, expect):
    """Four ways to fail, four distinct reasons. "The verdict is invalid" is not
    something an operator can act on at 3am, so each arm names what is wrong.

    Implements: TC-327
    """
    path = tmp_path / "v.md"
    if line is not None:
        path.write_text(line + "\n")
    why = ab.verdict_refusal("disposition", path)
    assert why and expect in why


def test_the_review_scorer_cannot_serve_this_grammar():
    """Why the table exists rather than reusing `score_reviews.parse_verdict`:
    that parser knows only the REVIEW vocabulary, so four of the five
    adjudicator lines (which say `OUTCOME:`) and the fifth (which says
    `VERDICT: MEANING`) would all read as unparseable — and an unparseable
    verdict is treated as no verdict."""
    scorer = load_script("score_reviews")
    parsed = scorer.parse_verdict("OUTCOME: PARTIAL successors=1\n")
    assert parsed.verdict is None


def test_a_judge_that_commits_without_ruling_does_not_complete(tmp_path):
    """M5, end to end. The session commits the `WI:` trailer that makes a WORKER
    done — and stays incomplete, because an adjudication's deliverable is the
    verdict artifact, not the commit. Without this arm the loop reported a
    ruling that was never made."""
    repo = _disposition_repo(tmp_path)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "registry + report")
    proc, prompts = _session(tmp_path, repo, "WI-301", "NONE")
    assert "INDEPENDENT adjudicator" in prompts, "the brief was not even sent"
    assert proc.returncode != agent_loop.EXIT_DONE, proc.stdout
    assert "not complete — no verdict was written" in proc.stdout
    # The trailer IS there — which is exactly why the trailer alone is not the checks.
    assert "WI-301" in _git(repo, "log", "--format=%(trailers:key=WI,valueonly)")


def test_a_malformed_outcome_line_does_not_complete(tmp_path):
    """The other half: the artifact exists, so a presence check would pass, but
    its machine line is outside the closed enum. A prose verdict is not a typed
    one — the whole reason these briefs end in a closed enum."""
    repo = _disposition_repo(tmp_path)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "registry + report")
    proc, _prompts = _session(tmp_path, repo, "WI-301", "OUTCOME: PROBABLY-FINE")
    assert proc.returncode != agent_loop.EXIT_DONE, proc.stdout
    assert "not complete" in proc.stdout and "not one of" in proc.stdout


# --- the consolidation brief (the 2026-09-02 restructure plan §1.4) -----------


def _consolidate_repo(tmp_path, extra=(), digests=None, scope="WI-401;WI-402"):
    """A repo whose queue holds an overlapping pair and the `consolidate` row an
    idle-station census minted over it."""
    consolidate = load_script("consolidate")
    repo = _repo(tmp_path)
    req = repo / "docs" / "requirements"
    req.mkdir(parents=True)
    (req / "system-requirements.csv").write_text(SPINE_SRS, encoding="utf-8")
    (req / "low-level-requirements.csv").write_text(SPINE_LLRS, encoding="utf-8")
    (repo / "docs" / "test").mkdir(parents=True)
    (repo / "docs" / "test" / "test-cases.csv").write_text(SPINE_TCS, encoding="utf-8")
    rows = [
        {
            "WI-ID": "WI-401",
            "Title": "harden the adder",
            "SR-Refs": "SR-001",
            "SpecRef": "docs/plans/adder.md",
        },
        {
            "WI-ID": "WI-402",
            "Title": "rewrite the adder tests",
            "SR-Refs": "SR-001",
            "SpecRef": "docs/plans/adder.md",
        },
        {"WI-ID": "WI-410", "Title": "something unrelated"},
    ] + list(extra)
    _write_rows(repo, rows)
    live = consolidate.read_rows(repo)
    cell = consolidate.digests(repo, live) if digests is None else digests
    _write_rows(
        repo,
        [
            {
                "WI-ID": "WI-420",
                "Title": "adjudicate queue overlap",
                "SafetyClass": "adjudication",
                "Brief": "consolidate",
                "SpecRef": "docs/work/README.md",
                "Adjudicates": scope,
                "Digests": cell,
                "Priority": "9",
            }
        ],
    )
    return repo, {
        r["WI-ID"]: r
        for r in load_script("agent_common").read_spec_rows(repo / "docs" / "work")
    }


def test_the_consolidate_brief_composes_every_slot_from_the_registry(tmp_path):
    repo, rows = _consolidate_repo(tmp_path)
    values, why = ab.consolidate_values(repo, rows["WI-420"])
    assert why is None, why
    assert set(values) == {
        "candidate",
        "open_rows",
        "spine",
        "mechanical",
        "digests",
        "prior",
    }
    # The cluster is rendered WHOLE — the verdict quotes each absorbed row's
    # Done-when into the successor verbatim, and a judge shown a summary
    # paraphrases.
    assert "=== WI-401" in values["candidate"] and "=== WI-402" in values["candidate"]
    # ...and the rows that are NOT the cluster are the other evidence, once.
    assert "- WI-410" in values["open_rows"]
    assert "WI-401" not in values["open_rows"]
    # The spine the cluster cites, at both tiers.
    assert "SR-001" in values["spine"] and "LLR-001" in values["spine"]
    assert "shall add two numbers" in values["spine"]
    # The pre-filter's findings, re-derived live rather than replayed.
    assert "share one spec of record" in values["mechanical"]
    # BOTH digest pairs: a recorded pair alone is a number with nothing to
    # compare against, and the slot exists to make staleness detectable.
    assert "recorded at the mint" in values["digests"]
    assert "as the tree is now" in values["digests"]
    assert values["prior"] == ab.NO_PRIOR
    text, why = ab.compose(repo, rows["WI-420"], repo / "docs/reviews/v.md")
    assert why is None, why
    assert "INDEPENDENT adjudicator" in text and "CONSOLIDATE" in text
    assert "consolidate" in ab.ROUTED


def test_a_cluster_citing_no_spine_still_composes_with_the_literal(tmp_path):
    """Plan §1.4: `{spine}` is then the literal, STATED and never blank —
    contradiction with the spine is one of three questions and the other two
    remain, so this composes rather than refusing."""
    repo, rows = _consolidate_repo(
        tmp_path,
        extra=[
            {"WI-ID": "WI-403", "Title": "one plan row", "SpecRef": "docs/plans/x.md"},
            {
                "WI-ID": "WI-404",
                "Title": "other plan row",
                "SpecRef": "docs/plans/x.md",
            },
        ],
        scope="WI-403;WI-404",
    )
    values, why = ab.consolidate_values(repo, rows["WI-420"])
    assert why is None, why
    assert values["spine"] == ab.NO_SPINE
    assert "share one spec of record" in values["mechanical"]


def test_a_consolidation_declaring_no_scope_refuses(tmp_path):
    """An unstated boundary read as "every queued row" would let one verdict
    absorb the whole backlog — the same widening `Adjudicates` closed for the
    first-acceptance brief."""
    repo, rows = _consolidate_repo(tmp_path, scope="")
    values, why = ab.consolidate_values(repo, rows["WI-420"])
    assert values is None and "declares no `Adjudicates` scope" in why


def test_a_consolidation_with_no_digests_cell_refuses(tmp_path):
    """Without the pair, the verdict cannot be told stale from fresh and the
    census cannot tell that this queue state has been judged — so the row is
    HELD for an operator rather than briefed."""
    repo, rows = _consolidate_repo(tmp_path, digests="")
    values, why = ab.consolidate_values(repo, rows["WI-420"])
    assert values is None and "no usable `Digests` cell" in why


def test_a_cluster_row_that_left_the_queue_refuses_by_name(tmp_path):
    """EVERY row of the cluster or none. A consolidation ABSORBS the rows it is
    shown, so a brief over the survivors produces a verdict whose `supersedes`
    silently omits one — which the close cannot detect, because the absent row
    is absent from the verdict too."""
    repo, rows = _consolidate_repo(tmp_path)
    spec = repo / "docs" / "work" / "queued" / "WI-402-rewrite-the-adder-tests.md"
    assert spec.is_file(), sorted(p.name for p in spec.parent.iterdir())
    spec.unlink()
    values, why = ab.consolidate_values(repo, rows["WI-420"])
    assert values is None and "WI-402" in why and "no longer queued" in why


def test_a_cluster_whose_overlap_dissolved_refuses_rather_than_briefing(tmp_path):
    """`evidence_gap_values`' rule, one brief over: the census is RE-RUN at
    composition time, so a judge rules on the state of the world it is actually
    in. A cluster whose overlap is gone would otherwise brief a session about a
    contradiction that no longer exists."""
    repo, rows = _consolidate_repo(tmp_path)
    work = repo / "docs" / "work" / "queued"
    for name, spec_line in (
        ("WI-401-harden-the-adder.md", 'specref = "docs/plans/one.md"'),
        ("WI-402-rewrite-the-adder-tests.md", 'specref = "docs/plans/two.md"'),
    ):
        path = work / name
        text = path.read_text(encoding="utf-8")
        text = re.sub(r"(?m)^specref = .*$", spec_line, text)
        text = re.sub(r"(?m)^sr_refs = .*$", "sr_refs = []", text)
        path.write_text(text, encoding="utf-8")
    values, why = ab.consolidate_values(repo, rows["WI-420"])
    assert values is None and "dissolved" in why


def test_prior_names_what_earlier_consolidations_absorbed(tmp_path):
    """`{prior}` is read from the REGISTRY — the absorbed rows' own status and
    lineage — and never from a verdict file: rule 1, a judge's evidence is a
    record and not a claim."""
    repo, rows = _consolidate_repo(
        tmp_path,
        extra=[
            {
                "WI-ID": "WI-390",
                "Title": "absorbed a",
                "Status": "restructured",
                "Supersedes": "WI-395",
            },
            {
                "WI-ID": "WI-391",
                "Title": "absorbed b",
                "Status": "restructured",
                "Supersedes": "WI-395",
            },
            {
                "WI-ID": "WI-395",
                "Title": "the successor",
                "Supersedes": "WI-390;WI-391",
            },
            # The judgement that absorbed them: without its recorded verdict the
            # line is labelled by hand (tests/test_consolidate.py pins that arm).
            {
                "WI-ID": "WI-389",
                "Title": "the consolidation that judged them",
                "Status": "done",
                "SafetyClass": "adjudication",
                "Brief": "consolidate",
                "Adjudicates": "WI-390;WI-391",
            },
        ],
    )
    # ...and the verdict it recorded: guard 3 reads the ENACTED outcome.
    (judge,) = (repo / "docs" / "work" / "complete").glob("WI-389-*.md")
    judge.write_text(
        judge.read_text(encoding="utf-8")
        + "\n## Deliverable\n\nJudged.\n\n## Context\n\nThe census's cluster.\n"
        + '\n## Consolidation\n\n```toml\noutcome = "consolidate"\n```\n'
        + '\n## Dispositions\n\n```toml\ntitle = "the successor"\n'
        + 'supersedes = ["WI-390", "WI-391"]\n```\n',
        encoding="utf-8",
        newline="\n",
    )
    values, why = ab.consolidate_values(repo, rows["WI-420"])
    assert why is None, why
    assert values["prior"] == (
        "- WI-395 absorbed WI-390 (judged by WI-389), WI-391 (judged by WI-389)"
    )


# --- the tier questions, composed from one home (WI-854) ----------------------
#
# The judging questions per spine tier have ONE home the kit ships beside the
# prompt templates. The first-acceptance and amendment briefs (and each combined
# section composing them) carry the sections for the tiers of the rows they
# judge, read from that home at render time; the skill points at it and holds
# no copy; an absent or unreadable home refuses the render.

_SN_HEAD = "## 1. At SN intake"
_SR_HEAD = "## 2. At SR derivation"
_LLR_HEAD = "## 3. At LLR and TC"
_EVERY_HEAD = "## 0. Every row"
_ARCH_HEAD = "## 4. At DevStg-Arch"

# The architecture-stage section serves the LLR tier: the first LLR sitting at
# a component scope, or one that re-cuts it, is the act a decomposition
# judgement feeds; at any other LLR sitting the decomposition record is not
# supplied, never a ground for a return.


def _heads(text):
    heads = (_EVERY_HEAD, _SN_HEAD, _SR_HEAD, _LLR_HEAD, _ARCH_HEAD)
    return [h for h in heads if h in text]


def test_a_first_acceptance_brief_carries_the_questions_for_its_rows_tiers(tmp_path):
    """Implements: TC-161"""
    # The row judged is an LLR, so the brief carries the every-row questions,
    # the LLR/TC tier's and the architecture stage's, and neither the need
    # tier's nor the requirement tier's.
    repo = _first_acceptance_repo(tmp_path)
    text, why = ab.compose(repo, _fa_row(), repo / "docs/reviews/v.md")
    assert why is None, why
    assert _heads(text) == [_EVERY_HEAD, _LLR_HEAD, _ARCH_HEAD]
    assert "tiers:" not in text  # the home's section markers are not sent


def test_an_amendment_brief_carries_the_questions_for_its_rows_tiers(tmp_path):
    """Implements: TC-161"""
    repo = _amendment_repo(tmp_path)
    text, why = ab.compose(repo, _am_row(), repo / "docs/reviews/v.md")
    assert why is None, why
    assert _heads(text) == [_EVERY_HEAD, _SR_HEAD]
    (tmp_path / "need").mkdir()
    need = _need_amendment_repo(tmp_path / "need")
    text, why = ab.compose(need, _am_row(Adjudicates="SN-001"), need / "v.md")
    assert why is None, why
    assert _heads(text) == [_EVERY_HEAD, _SN_HEAD]


def test_each_combined_section_carries_its_own_rows_tier_questions(tmp_path):
    """Implements: TC-161"""
    repo = _first_acceptance_repo(tmp_path)
    row = _fa_row(Brief="combined", Adjudicates="first-acceptance:LLR-001")
    text, why = ab.compose(repo, row, repo / "docs/reviews/v.md")
    assert why is None, why
    section = text.split("=== SECTION `## first-acceptance` ===", 1)[1]
    assert _heads(section) == [_EVERY_HEAD, _LLR_HEAD, _ARCH_HEAD]


def _home(path, body):
    path.write_text(body, encoding="utf-8")
    return path


def test_a_change_to_the_home_changes_the_brief(tmp_path, monkeypatch):
    """Implements: TC-161"""
    repo = _first_acceptance_repo(tmp_path)
    home = _home(
        tmp_path / "home.md",
        "<!-- notes -->\n# Title\n\n## Q for LLR\n<!-- tiers: LLR -->\n"
        "- the one LLR question\n\n## Q for SR\n<!-- tiers: SR -->\n"
        "- the one SR question\n",
    )
    monkeypatch.setattr(ab.amendment_brief, "QUESTIONS_HOME", home)
    text, why = ab.compose(repo, _fa_row(), repo / "v.md")
    assert why is None, why
    assert "- the one LLR question" in text
    assert "the one SR question" not in text
    assert _LLR_HEAD not in text  # the shipped home was not read
    _home(home, home.read_text(encoding="utf-8").replace("one LLR", "changed LLR"))
    changed, why = ab.compose(repo, _fa_row(), repo / "v.md")
    assert why is None, why
    assert "- the changed LLR question" in changed and changed != text


@pytest.mark.parametrize("make", ["absent", "directory", "undecodable"])
def test_an_absent_or_unreadable_home_refuses_the_render(tmp_path, monkeypatch, make):
    """Implements: TC-161"""
    repo = _first_acceptance_repo(tmp_path)
    home = tmp_path / "home.md"
    if make == "directory":
        home.mkdir()
    elif make == "undecodable":
        home.write_bytes(b"## Q\n<!-- tiers: LLR -->\n\xff\xfe\xfa\n")
    monkeypatch.setattr(ab.amendment_brief, "QUESTIONS_HOME", home)
    for row in (
        _fa_row(),
        _fa_row(Brief="combined", Adjudicates="first-acceptance:LLR-001"),
    ):
        text, why = ab.compose(repo, row, repo / "v.md")
        assert text is None
        assert "tier questions" in why and str(home) in why, why


@pytest.mark.parametrize(
    "body, expect",
    [
        ("## Q\n- a question with no tiers line\n", "declares no tiers"),
        ("## Q\n<!-- tiers: SR -->\n- only the SR tier\n", "no questions for"),
        ("# Title only\n", "no questions for"),
    ],
)
def test_a_home_that_cannot_answer_the_rows_tiers_refuses(
    tmp_path, monkeypatch, body, expect
):
    """Implements: TC-161"""
    repo = _first_acceptance_repo(tmp_path)
    monkeypatch.setattr(
        ab.amendment_brief, "QUESTIONS_HOME", _home(tmp_path / "home.md", body)
    )
    text, why = ab.compose(repo, _fa_row(), repo / "v.md")
    assert text is None
    assert expect in why, why


def _question_lines(text):
    """Each question's opening, as the home states it: a bullet's first 60
    characters, long enough that a match is a copy and not a shared idiom."""
    return [
        line.strip()[:60]
        for line in text.splitlines()
        if line.startswith("- ") and len(line.strip()) >= 40
    ]


def test_no_second_copy_of_the_questions_exists(tmp_path):
    """Implements: TC-161"""
    # The skill and the templates read the home; none of them restates it. A
    # question whose opening reappears in any of them is the second home this
    # change removed.
    home = ab.amendment_brief.QUESTIONS_HOME.read_text(encoding="utf-8")
    openings = _question_lines(home)
    assert len(openings) > 20
    kit = ab.amendment_brief.QUESTIONS_HOME.parent.parent
    readers = list((kit / "prompts").glob("*.template.md"))
    readers += list((kit / "skills" / "spine-authoring").rglob("*.md"))
    repo_root = kit.parent
    for agent_dir in (".claude", ".agents", ".gemini"):
        readers += list(
            (repo_root / agent_dir / "skills" / "spine-authoring").rglob("*.md")
        )
    assert any("SKILL.md" == p.name for p in readers)
    for path in readers:
        body = path.read_text(encoding="utf-8")
        copied = [o for o in openings if o in body]
        assert copied == [], "{} restates {}".format(path, copied[:3])


# --- the perspectives a decomposition round's sitting brief carries -----------
#
# A first acceptance of an SR, or an amendment of an accepted need, is a
# decomposition round: the brief carries the question of every declared hat
# applicable to the round's parent needs and asks for one outcome per hat. Any
# other sitting says it is none. The slot is filled only where the template
# declares it, a combined sitting carries the questions once over the union of
# its sections' parents, and a roster that exists and does not parse refuses a
# round's brief by name.

_HAT_ROSTER = """
[hat.ALWAYS-ON]
applies_when = "always"
asks = "always-on question?"
listens_for = "always-on failure"

[hat.NEED-A]
applies_when = 'tags contains "need-a"'
asks = "need-a question?"
listens_for = "need-a failure"

[hat.NEED-B]
applies_when = 'tags contains "need-b"'
asks = "need-b question?"
listens_for = "need-b failure"

[hat.UNREACHED]
applies_when = 'tags contains "nobody"'
asks = "unreached question?"
listens_for = "unreached failure"
"""
_MALFORMED_ROSTER = "[hat.BROKEN\n"
_ROSTER_REL = "docs/requirements/hats.toml"
_HAT_QUESTIONS = (
    "always-on question?",
    "need-a question?",
    "need-b question?",
    "unreached question?",
)

# SN-001 (tag need-a) is SR-001's parent; SN-002 (tag need-b) is the parent of
# the SR-002 a lane drafts.
_HAT_NEEDS = (
    "[need.SN-001]\n"
    'status = "Accepted"\n'
    'need = "{}"\n'
    'why = "why"\n'
    'priority = "M"\n'
    'acceptance = "ac"\n'
    'tags = ["need-a"]\n'
    "\n[need.SN-002]\n"
    'status = "Accepted"\n'
    'need = "a team can subtract"\n'
    'why = "why"\n'
    'priority = "M"\n'
    'acceptance = "ac"\n'
    'tags = ["need-b"]\n'
)
_DRAFTED_SR = (
    "SR-002,Subtracts,SN-002,The system shall subtract two numbers.,the demo "
    "needs it,the difference is right,Must,Test,Drafted,P1,core\n"
)


def _write_roster(repo, roster):
    if roster is not None:
        path = repo / "docs" / "requirements" / "hats.toml"
        path.write_text(roster, encoding="utf-8")
    return repo


def _hat_repo(
    tmp_path, roster=_HAT_ROSTER, amend_need=False, drafted_sr=False, amended_sr=False
):
    """The demo spine with two accepted needs, seeded, on a dial that releases
    the requirement rungs; then SN-001's text amended and/or an SR-002 under
    SN-002 drafted (or, with `amended_sr`, accepted before the seed and its
    text amended after it), and the roster written."""
    repo = _spine_repo(tmp_path)
    set_process_key(repo, "authority", "operator_accepts_through", "DevStg-Needs")
    needs = repo / "docs" / "requirements" / "stakeholder-needs.toml"
    needs.write_text(_HAT_NEEDS.format("a team can use it"), encoding="utf-8")
    srs = repo / "docs" / "requirements" / "system-requirements.csv"
    if amended_sr:
        accepted = _DRAFTED_SR.replace(",Drafted,", ",Accepted,")
        srs.write_text(srs.read_text(encoding="utf-8") + accepted, encoding="utf-8")
    baseline_snapshot.copy_live(repo, seed=True)
    if amend_need:
        needs.write_text(_HAT_NEEDS.format("a team can use the kit"), encoding="utf-8")
    if amended_sr:
        text = srs.read_text(encoding="utf-8")
        text = text.replace("subtract two numbers", "subtract two integers")
        srs.write_text(text, encoding="utf-8")
    if drafted_sr:
        srs.write_text(srs.read_text(encoding="utf-8") + _DRAFTED_SR, encoding="utf-8")
    return _write_roster(repo, roster)


def _not_a_round():
    line = getattr(plan_briefs, "NOT_A_ROUND", None)
    assert isinstance(line, str) and line.strip(), "plan_briefs states no NOT_A_ROUND"
    return line


def _composed(repo, row, prompt_templates=None):
    text, why = ab.compose(repo, row, repo / "docs/reviews/v.md", prompt_templates)
    assert why is None, why
    return text


def test_a_first_acceptance_of_a_drafted_sr_carries_the_hat_block(tmp_path):
    """Implements: TC-399"""
    repo = _hat_repo(tmp_path, drafted_sr=True)
    text = _composed(repo, _fa_row(Adjudicates="SR-002"))
    assert "SR-002 [AWAITING FIRST ACCEPTANCE]" in text
    assert "always-on question?" in text
    assert "need-b question?" in text  # SR-002's parent need reaches its hat
    assert "need-a question?" not in text  # SN-001 is no parent of this round
    assert "unreached question?" not in text
    assert "- HAT " in text  # the verdict is asked for one outcome per hat


def test_a_first_acceptance_of_llr_and_tc_rows_only_says_no_decomposition_round(
    tmp_path,
):
    """Implements: TC-399"""
    repo = _write_roster(_first_acceptance_repo(tmp_path), _HAT_ROSTER)
    text = _composed(repo, _fa_row())
    assert _not_a_round() in text
    assert not [q for q in _HAT_QUESTIONS if q in text]


def test_an_amendment_of_an_accepted_need_carries_the_hat_block(tmp_path):
    """Implements: TC-399"""
    repo = _hat_repo(tmp_path, amend_need=True)
    text = _composed(repo, _am_row(Adjudicates="SN-001"))
    assert "always-on question?" in text
    assert "need-a question?" in text  # the amended need reaches its own hat
    assert "need-b question?" not in text
    assert "- HAT " in text


def test_an_amendment_of_an_sr_only_says_no_decomposition_round(tmp_path):
    """Implements: TC-399"""
    repo = _write_roster(_amendment_repo(tmp_path), _HAT_ROSTER)
    text = _composed(repo, _am_row())
    assert _not_a_round() in text
    assert not [q for q in _HAT_QUESTIONS if q in text]


def test_an_amendment_round_reaches_the_need_of_every_sr_it_judges(tmp_path):
    """Implements: TC-399"""
    # SN-001 (need-a) is amended, which makes the round; SR-002, amended in
    # the same sitting, names SN-002 (need-b), which joins the round's
    # parents although an amended SR alone makes no round.
    repo = _hat_repo(tmp_path, amend_need=True, amended_sr=True)
    text = _composed(repo, _am_row(Adjudicates="SN-001;SR-002"))
    assert "subtract two integers" in text  # SR-002 is judged here
    assert "need-a question?" in text
    assert "need-b question?" in text
    assert "unreached question?" not in text


def test_a_combined_round_reaches_the_need_of_an_sr_another_section_amends(
    tmp_path,
):
    """Implements: TC-399"""
    # The first-acceptance section's drafted SR-002 (under SN-002) makes the
    # round; the amendment section's SR-001 names SN-001, whose hat the
    # sitting's one perspectives part carries too.
    repo = _hat_repo(tmp_path, drafted_sr=True)
    _amend(repo)
    row = _am_row(
        Brief="combined", Adjudicates="amendment:SR-001;first-acceptance:SR-002"
    )
    text = _composed(repo, row)
    head = text.index(_PERSPECTIVES_HEAD)
    for question in ("always-on question?", "need-a question?", "need-b question?"):
        assert text.count(question) == 1, question
        assert text.index(question) > head, question
    assert "unreached question?" not in text


_MKPROMPT = ROOT / "scripts" / "coordinator" / "mkprompt.py"
_AUTHOR_TEMPLATE = ROOT / "scripts" / "coordinator" / "terra-spine-prompt.template.md"


def test_the_spine_authors_hats_value_puts_the_sittings_questions(tmp_path):
    # A turn that amends SN-001 (need-a) and SR-002 (under SN-002, need-b) is
    # a decomposition round. Its HATS value names each need the sitting
    # reaches: the amended need and the need the amended SR names. The real
    # author prompt then asks exactly the sitting's questions.
    repo = _hat_repo(tmp_path, amend_need=True, amended_sr=True)
    sitting = _composed(repo, _am_row(Adjudicates="SN-001;SR-002"))
    spec = {column: "" for column in wi_convert.COLUMNS}
    spec.update({"WI-ID": "WI-301", "Title": "a mixed amendment", "Status": "queued"})
    wi_convert.write_spec_file(repo / "docs" / "work", spec)
    out = tmp_path / "author-prompt.md"
    proc = run_py(
        [
            _MKPROMPT,
            _AUTHOR_TEMPLATE,
            out,
            "WI=WI-301",
            "LANE=" + repo.name,
            "WTROOT=" + repo.parent.as_posix(),
            "PY=python",
            "BASE=0000000",
            "SPEC=docs/work/unused.md",
            "CHANGES=SN-001;SR-002",
            "TESTS=",
            "HATS=SN-001;SN-002",
            "RESERVED=none",
        ],
        cwd=tmp_path,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    author = out.read_text(encoding="utf-8")

    def asked(text):
        return {question for question in _HAT_QUESTIONS if question in text}

    assert "need-b question?" in asked(sitting)
    assert asked(author) == asked(sitting)


_OVERRIDE = (
    "An operator's own first-acceptance brief, written before the hats slot.\n"
    "{chain}\n\n{baseline}\n\n{questions}\n\n"
    "Write your verdict to {verdict} for {wi}.\n"
)


def test_an_override_without_the_hats_slot_composes_unchanged(tmp_path):
    """Implements: TC-399"""
    # Over a malformed roster, in a round: the override declares no slot, so
    # its brief is the plain fill of the assembler's values and the roster is
    # never read.
    repo = _hat_repo(tmp_path, roster=_MALFORMED_ROSTER, drafted_sr=True)
    row = _fa_row(Adjudicates="SR-002")
    key = ab.BRIEF_PROMPTS["first-acceptance"]
    text = _composed(repo, row, {key: _OVERRIDE})
    values, why = ab.first_acceptance_values(repo, row)
    assert why is None, why
    declared = ab.prompts.slots(_OVERRIDE)
    values = {k: v for k, v in values.items() if k in declared}
    values.update(verdict=str(repo / "docs/reviews/v.md"), wi="WI-301")
    assert text == ab.prompts.fill(key, _OVERRIDE, values)
    # The shipped template declares the slot, so the same round refuses there.
    shipped, why = ab.compose(repo, row, repo / "docs/reviews/v.md")
    assert shipped is None, "a malformed roster composed a round's brief"
    assert _ROSTER_REL in why.replace("\\", "/"), why


_PERSPECTIVES_HEAD = "=== THIS SITTING'S PERSPECTIVES ==="
_SECTION_HEAD = "=== SECTION `## "


def test_a_combined_sitting_carries_the_hat_questions_once_over_the_union(tmp_path):
    """Implements: TC-399"""
    # The amendment section amends SN-001 (need-a); the first-acceptance section
    # drafts SR-002 under SN-002 (need-b). One perspectives part follows the
    # last section and carries the union, each question once.
    repo = _hat_repo(tmp_path, amend_need=True, drafted_sr=True)
    row = _am_row(
        Brief="combined", Adjudicates="amendment:SN-001;first-acceptance:SR-002"
    )
    text = _composed(repo, row)
    assert text.count(_SECTION_HEAD) == 2
    assert text.count(_PERSPECTIVES_HEAD) == 1
    head = text.index(_PERSPECTIVES_HEAD)
    assert head > text.rindex(_SECTION_HEAD)
    for question in ("always-on question?", "need-a question?", "need-b question?"):
        assert text.count(question) == 1, question
        assert text.index(question) > head, question
    assert "unreached question?" not in text


def test_a_combined_sitting_that_is_no_round_states_it_once(tmp_path):
    """Implements: TC-399"""
    # An amended SR and a drafted LLR: neither section is a decomposition
    # round, and the sitting says so once.
    repo = _first_acceptance_repo(tmp_path)
    _amend(repo)
    _write_roster(repo, _HAT_ROSTER)
    row = _fa_row(
        Brief="combined", Adjudicates="amendment:SR-001;first-acceptance:LLR-001"
    )
    text = _composed(repo, row)
    assert text.count(_not_a_round()) == 1
    assert not [q for q in _HAT_QUESTIONS if q in text]


def test_a_malformed_roster_refuses_a_round_sitting_by_name(tmp_path):
    """Implements: TC-399"""
    repo = _hat_repo(tmp_path, roster=_MALFORMED_ROSTER, drafted_sr=True)
    text, why = ab.compose(
        repo, _fa_row(Adjudicates="SR-002"), repo / "docs/reviews/v.md"
    )
    assert text is None, "a malformed roster composed a round's brief"
    assert _ROSTER_REL in why.replace("\\", "/"), why


_NO_HATS_BRIEFS = sorted(
    {key for brief, key in ab.BRIEF_PROMPTS.items() if brief not in ab.QUESTION_BRIEFS}
    | {ab.prompts.ADJUDICATE_COMBINED, ab.prompts.ADJUDICATE_ACT}
)


@pytest.mark.parametrize("key", _NO_HATS_BRIEFS)
def test_no_other_brief_declares_the_hats_slot(key):
    """Only the two spine sitting templates carry the perspectives slot; the
    done-when, evidence-gap, rejudge, disposition, consolidate, dispute, act and
    combined templates do not. Adequacy witness: a `{hats}` slot added to the
    done-when template (or a combined template that declared it beside its
    sections' own) fails here.

    Implements: TC-399
    """
    assert "hats" not in ab.prompts.slots(ab.prompts.load(key))


_HAT_LINES = (
    "- HAT ALWAYS-ON -> no finding -> the rows name their authority\n"
    "- HAT NEED-A -> SR-001 -> it raised the bound\n"
)
_AMENDMENT_VERDICT = "VERDICT: CLARITY rows=1\n- [CLARITY] SR-001 -> a rewording\n"
_FIRST_ACCEPTANCE_VERDICT = (
    "OUTCOME: ACCEPT rows=2\n"
    "- [ACCEPT] LLR-001 -> ready\n"
    "- [RETURN] TC-001 -> its expected result is vague\n"
)
_COMBINED_VERDICT = (
    "SITTING: JUDGED kinds=amendment;first-acceptance\n\n"
    "## amendment\n\n" + _AMENDMENT_VERDICT + "\n## first-acceptance\n\n"
    "" + _FIRST_ACCEPTANCE_VERDICT
)


def _rulings(text, brief, kinds):
    """What a verdict rules: its parsed machine lines, each part's row
    rulings, and the rows it authorizes an act on."""
    parsed, why = ksitting.parse(text, brief, kinds)
    assert why is None, why
    binding = ksitting.render_requested(brief, kinds, "recorded")
    recorded = ksitting.recorded(text, binding)
    assert recorded, text
    rows = {kind: part[3] for kind, part in recorded.items()}
    return parsed, rows, ksitting.judged_rows(recorded)


@pytest.mark.parametrize(
    "brief, kinds, verdict",
    [
        ("amendment", ("amendment",), _AMENDMENT_VERDICT),
        ("first-acceptance", ("first-acceptance",), _FIRST_ACCEPTANCE_VERDICT),
        (ksitting.SITTING, ("amendment", "first-acceptance"), _COMBINED_VERDICT),
    ],
    ids=["amendment", "first-acceptance", "combined"],
)
def test_hat_outcome_lines_change_no_ruling(brief, kinds, verdict):
    """A verdict naming each hat's outcome on `- HAT <NAME> -> ...` lines
    parses to the same machine lines, row rulings and authorized rows as the
    same verdict without them: the outcome lines are neither row lines nor
    machine lines. Adequacy witness: a reader counting any `- ` line under a
    kind as a row line would add a ruling for `ALWAYS-ON` or `NEED-A`, and a
    reader taking `HAT` as a keyword would refuse the verdict.

    Implements: TC-399
    """
    plain = _rulings(verdict, brief, kinds)
    with_hats = _rulings(verdict + _HAT_LINES, brief, kinds)
    assert with_hats == plain
    assert plain[2], "the fixture verdict authorizes no act"


# --- the stopping-boundary line a round's composed brief carries --------------

_STOPPING_FORM = "- STOPPING BOUNDARY "
_PLACEMENT = "under the last section's `## <kind>` heading"
_NO_HATS = plan_briefs.hats_roster.NO_HATS

# UNREACHED is the only hat, and neither need carries its tag.
_UNREACHED_ROSTER = """
[hat.UNREACHED]
applies_when = 'tags contains "nobody"'
asks = "unreached question?"
listens_for = "unreached failure"
"""


def _draft_llr(repo):
    llrs = repo / "docs" / "requirements" / "low-level-requirements.csv"
    text = llrs.read_text(encoding="utf-8")
    text = text.replace("TC-001,Accepted,", "TC-001,Drafted,")
    llrs.write_text(text, encoding="utf-8")


def _round_by_first_acceptance(tmp_path):
    """A combined sitting whose drafted SR-002 alone makes the round."""
    repo = _hat_repo(tmp_path, drafted_sr=True)
    _amend(repo)
    return repo, "amendment:SR-001;first-acceptance:SR-002"


def _round_by_amendment(tmp_path):
    """A combined sitting whose amended SN-001 alone makes the round."""
    repo = _hat_repo(tmp_path, amend_need=True)
    _draft_llr(repo)
    return repo, "amendment:SN-001;first-acceptance:LLR-001"


def _round_by_both(tmp_path, roster=_HAT_ROSTER):
    """A combined sitting that both its sections make a round."""
    repo = _hat_repo(tmp_path, roster=roster, amend_need=True, drafted_sr=True)
    return repo, "amendment:SN-001;first-acceptance:SR-002"


def _sr_amended_alone(tmp_path):
    return _write_roster(_amendment_repo(tmp_path), _HAT_ROSTER), _am_row()


def _llr_and_tc_rows_only(tmp_path):
    return _write_roster(_first_acceptance_repo(tmp_path), _HAT_ROSTER), _fa_row()


def _combined_non_round(tmp_path):
    repo = _first_acceptance_repo(tmp_path)
    _amend(repo)
    scope = "amendment:SR-001;first-acceptance:LLR-001"
    row = _fa_row(Brief="combined", Adjudicates=scope)
    return _write_roster(repo, _HAT_ROSTER), row


@pytest.mark.parametrize(
    "made_by, row",
    [
        ({"drafted_sr": True}, _fa_row(Adjudicates="SR-002")),
        ({"amend_need": True}, _am_row(Adjudicates="SN-001")),
    ],
    ids=["drafted-sr", "amended-need"],
)
def test_a_round_sitting_composed_alone_carries_the_stopping_boundary_line_once(
    tmp_path, made_by, row
):
    """The real `compose` of either kind of round carries the line once,
    beside the hat outcome form.

    Implements: TC-399"""
    text = _composed(_hat_repo(tmp_path, **made_by), row)
    assert "- HAT " in text
    assert text.count(_STOPPING_FORM) == 1


@pytest.mark.parametrize(
    "build",
    [_round_by_first_acceptance, _round_by_amendment, _round_by_both],
    ids=["first-acceptance-makes-it", "amendment-makes-it", "both-make-it"],
)
def test_a_combined_round_carries_the_stopping_boundary_line_once_after_its_last_section(
    tmp_path, build
):
    """Whichever section makes the round, the sitting carries the line once,
    in the perspectives part that follows its last section.

    Implements: TC-399"""
    repo, scope = build(tmp_path)
    text = _composed(repo, _am_row(Brief="combined", Adjudicates=scope))
    assert text.count(_SECTION_HEAD) == 2
    assert text.count(_STOPPING_FORM) == 1
    head = text.index(_PERSPECTIVES_HEAD)
    assert head > text.rindex(_SECTION_HEAD)
    assert text.index(_STOPPING_FORM) > head
    assert _PLACEMENT in text[head:]


@pytest.mark.parametrize(
    "roster", [None, _UNREACHED_ROSTER], ids=["no-roster", "no-applicable-hat"]
)
def test_a_combined_round_with_no_applicable_hat_is_told_where_to_write_the_line(
    tmp_path, roster
):
    """A combined round with no hat to name has no outcome lines, yet its
    perspectives part carries the line and says which section it goes under.

    Implements: TC-399"""
    repo, scope = _round_by_both(tmp_path, roster=roster)
    text = _composed(repo, _am_row(Brief="combined", Adjudicates=scope))
    tail = text[text.index(_PERSPECTIVES_HEAD) :]
    assert _NO_HATS in tail
    assert "- HAT " not in tail
    assert tail.count(_STOPPING_FORM) == 1
    assert _PLACEMENT in tail


@pytest.mark.parametrize(
    "build",
    [_sr_amended_alone, _llr_and_tc_rows_only, _combined_non_round],
    ids=["sr-amended-alone", "llr-and-tc-rows-only", "combined-non-round"],
)
def test_a_sitting_that_is_no_round_carries_no_stopping_boundary_line(tmp_path, build):
    """Each sitting outside the round classification says so once and carries
    no line. Adequacy witness: a line added to the template text reaches all
    three, and a round test widened to `amended` reaches the first and third.

    Implements: TC-399"""
    repo, row = build(tmp_path)
    text = _composed(repo, row)
    assert text.count(_not_a_round()) == 1
    assert _STOPPING_FORM not in text


# Names a row each verdict below rules, so a reader taking any line that names
# a row as a ruling is caught.
_STOPPING_LINES = (
    "- STOPPING BOUNDARY SR-001, LLR-001, TC-001 -> further splitting would "
    "only paraphrase the rows\n"
)


@pytest.mark.parametrize(
    "brief, kinds, verdict",
    [
        ("amendment", ("amendment",), _AMENDMENT_VERDICT),
        ("first-acceptance", ("first-acceptance",), _FIRST_ACCEPTANCE_VERDICT),
        (ksitting.SITTING, ("amendment", "first-acceptance"), _COMBINED_VERDICT),
    ],
    ids=["amendment", "first-acceptance", "combined"],
)
def test_stopping_boundary_lines_change_no_ruling(brief, kinds, verdict):
    """A verdict carrying a `- STOPPING BOUNDARY` line parses to the same
    machine lines, row rulings and authorized rows as the same verdict without
    it. Adequacy witness: a reader counting any `- ` line, or any line naming
    a row, as a ruling adds or overwrites one for the row the chain names.

    Implements: TC-399"""
    plain = _rulings(verdict, brief, kinds)
    assert _rulings(verdict + _STOPPING_LINES, brief, kinds) == plain
    assert plain[2], "the fixture verdict authorizes no act"


_REVIEWED = "Reviewed: {}\n".format("a" * 40)


@pytest.mark.parametrize(
    "line",
    [
        "verdict: APPROVE findings=0",  # the keyword in another case
        "VERDICT: APPROVED findings=0",  # a label outside the pair
        "VERDICT: APPROVE findings=0.5",  # a count that is not whole digits
        "VERDICT: APPROVE findings=0 and more",  # more on the line
    ],
)
def test_the_one_review_line_reader_takes_only_the_exact_form(line):
    """The sitting grammar's review-line reader is the one reader of a review
    round's VERDICT line: exactly one line naming the keyword, in any case, is
    taken, and only in the exact form `VERDICT: <APPROVE|CHANGES-REQUESTED>
    findings=<digits>`; the review filing boundary refuses every other form and
    the merge gate's round reader reads it as no verdict.

    Implements: TC-327
    """
    review_brief = load_script("review_brief")
    score_reviews = load_script("score_reviews")
    sha = "a" * 40
    approve = _REVIEWED + "VERDICT: APPROVE findings=0\n"
    changes = (
        _REVIEWED
        + "- [MAJOR] a.py:1 -> x -> y\nVERDICT: CHANGES-REQUESTED findings=1\n"
    )
    assert ksitting.review_line(approve) == (("APPROVE", 0), None)
    assert ksitting.review_line(changes) == (("CHANGES-REQUESTED", 1), None)
    for text in (approve, changes):
        assert review_brief.review_refusal(text, sha) is None
        assert score_reviews.parse_verdict(text).verdict is not None
    twice = approve + "VERDICT: APPROVE findings=0\n"
    for text in (_REVIEWED + line + "\n", twice):
        machine, refusal = ksitting.review_line(text)
        assert machine is None and refusal, text
        assert review_brief.review_refusal(text, sha), text
        assert score_reviews.parse_verdict(text).verdict is None, text


def test_a_single_kind_verdict_carries_no_kind_section(tmp_path):
    """A single-kind verdict is valid only with no kind-form section and
    exactly one complete line of its kind; the same complete line under a
    `## <kind>` heading, or twice, invalidates it.

    Implements: TC-327
    """
    line = "DONE-WHEN: CLARITY changes=1 digest=sha256:ab\n"
    path = tmp_path / "v.md"
    path.write_text(line, encoding="utf-8")
    assert ab.verdict_refusal("done-when", path) is None
    path.write_text("## done-when\n\n" + line, encoding="utf-8")
    assert "carries no `## <kind>` section" in ab.verdict_refusal("done-when", path)
    path.write_text(line + line, encoding="utf-8")
    assert ab.verdict_refusal("done-when", path)


def test_the_loops_binding_carries_its_findings_file_and_identities_through_the_outcome(
    tmp_path,
):
    """The loop's route binds through the one writer, non-exclusively: a
    dispute brief's findings-file record is written in the same call as its
    requested ids, an amendment brief's judged-text identities beside its
    kinds, and the outcome rewrite keeps both unchanged; a dispute brief
    naming no findings file binds none, which the reader reads as absent.

    Implements: TC-327
    """
    findings = "docs/reviews/wi-1/002-DISPUTE-findings.toml"
    dispute = tmp_path / "001-ADJUDICATE-d.md"
    prompt = "Rule each finding.\n\nDISPUTE: findings=F1\nFINDINGS-FILE: {}\n".format(
        findings
    )
    kinds = ab.bind_pending(dispute, "dispute", prompt)
    binding = ksitting.requested_path(dispute)
    text = open(binding, encoding="utf-8").read()
    assert ksitting.read_requested(text) == ("dispute", ("F1",), "pending")
    assert ksitting.read_findings_file(text) == findings
    assert ab.record_outcome(tmp_path, dispute, "dispute", kinds, False, "s")[0] == (
        "failed"
    )
    text = open(binding, encoding="utf-8").read()
    assert ksitting.read_requested(text)[2] == "failed"
    assert ksitting.read_findings_file(text) == findings
    amended = tmp_path / "001-ADJUDICATE-a.md"
    shown = "Judge.\nJUDGED-TEXT: LLR-001 sha256:0123456789abcdef\n"
    kinds = ab.bind_pending(amended, "amendment", shown)
    ab.record_outcome(tmp_path, amended, "amendment", kinds, False, "s")
    text = open(ksitting.requested_path(amended), encoding="utf-8").read()
    assert ksitting.read_requested(text) == ("amendment", ("amendment",), "failed")
    assert ksitting.read_identities(text) == (
        {"LLR-001": "sha256:0123456789abcdef"},
        None,
    )
    bare = tmp_path / "001-ADJUDICATE-n.md"
    ab.bind_pending(bare, "dispute", "Rule each finding.\n\nDISPUTE: findings=F1\n")
    text = open(ksitting.requested_path(bare), encoding="utf-8").read()
    assert "findings_file" not in text and ksitting.read_findings_file(text) is None
