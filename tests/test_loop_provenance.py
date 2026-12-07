"""Loop provenance: the `Loop-Session` trailer, the loop marker, and the history
check for a loop commit that changed an operator-held status (TC-242, TC-243).

A status change on a rung the acceptance level holds for an operator is supposed to
mean an operator judged. The loop's commits can be told apart from a person's only
if every one of them says it is the loop's, so the pieces pinned here are one
chain rather than four features:

  * the trailer's own grammar (`kitlib.provenance`) — format and parse round
    trip, the last trailer wins, and a missing, malformed or other-session
    trailer is refused naming the commit's subject;
  * the MARKER that tells a commit floor which commits are the loop's: set in
    the dispatcher's and the loop entry's own process environment, so every
    child they start inherits it, and never in a launcher script, so a person's
    shell does not;
  * the floors that hold a marked commit to the trailer: the merge ladder
    re-checks every commit in a lane's range (plumbing and --no-verify commits
    never reach a hook, and hooks are opt-in per checkout); the commit-msg hook
    half lives in tests/test_pre_commit_hook.py beside its siblings;
  * the attended RE-CLAIM, which closes a loop lane's trailer window for the
    commits after it only when it is empty, unmarked and names the lane, and
    which a later loop-writer commit re-opens; the held-status rung still
    judges a re-claimed lane whole;
  * every loop writer's message carrying the trailer — the claim, the refresh,
    the merge, the mint's bookkeeping commit, the handback close and the
    telemetry commit — and a refused telemetry commit reported, not swallowed;
  * the HISTORY CHECK (`check_trajectory.loop_held_status_findings`): each
    trailer-carrying commit that changed a status on a rung its OWN tree's dial
    holds is one advisory, merges skipped, a root commit diffed against the
    empty tree, and the pure dial comparison (`kitlib.authority`) on each rung.

Every git fixture is a real repository and the loop's own entry points run for
real; the only stand-ins are the two harness scripts a lane's refresh runs,
which record nothing and pass, because what is asserted is the message the
refresh commits, not the checks it ran.

Implements: TC-242, TC-243
"""

import ast
import json
import os
import stat
import subprocess
import sys

import pytest
from conftest import (
    MARKER_DECLARATION,
    ROOT,
    SCRIPTS,
    claim_on_trunk,
    declare_trunk,
    env_gate_skipif,
    hooks_on,
    lane_checkout,
    load_script,
    pin_autocrlf,
    run_py,
    skip_without_env_gates,
    write_wi_registry,
)
from integrate_fixtures import (
    T_BASE,
    T_CODE,
    T_LATER,
    T_VERDICT,
    _commit,
    _git,
    _rev,
    claim_repo,
    declare_generated,
    git_repo,
    integ,
)
from kitlib import authority, ladder, provenance
from kitlib import stage as kitstage

pytestmark = env_gate_skipif("git")

ac = integ.ac
ctraj = load_script("check_trajectory")
dispatch = load_script("dispatch")
handback = load_script("handback")
intake = load_script("intake")

SESSION = "20260926T101500Z-a1b2c3"
OTHER = "20260926T111500Z-d4e5f6"
MARK = provenance.LOOP_SESSION_ENV

FRAME = "docs/requirements/external.toml"
INTERFACES = "docs/requirements/interfaces.toml"
POLICY = "docs/process.toml"

GAP = "SR-001 is not Accepted (Status=Drafted)"


def _trailered(message, session=SESSION):
    """A commit message ending in the loop's trailer — a session's own commit."""
    return "{}\n\n{}".format(message, provenance.format_loop_trailer(session))


def _message(root, rev="HEAD"):
    return _git(root, "log", "-1", "--format=%B", rev)


# --- TC-242: the trailer's own grammar -----------------------------------------


def test_format_and_parse_round_trip():
    for session in (SESSION, OTHER, "s1", "run.7_b-2"):
        line = provenance.format_loop_trailer(session)
        assert line == "{}: {}".format(provenance.LOOP_TRAILER, session)
        assert provenance.parse_loop_trailer("fix it\n\nbody\n\n" + line) == session
    # A value the grammar refuses cannot be FORMATTED either, so no writer can
    # emit a trailer its own reader would call malformed.
    for bad in ("", "two words", "-leading-dash", "x" * 65):
        try:
            provenance.format_loop_trailer(bad)
        except ValueError:
            continue
        raise AssertionError("formatted a malformed session {!r}".format(bad))


def test_the_trailer_check_exits_1_printing_the_refusal_only_for_a_marked_bad_message(
    tmp_path,
):
    # The harness's trailer check over a message file: exit 1 with the refusal
    # printed when the marker is set and the trailer is missing; exit 0 for the
    # same message unmarked, and for a marked message carrying its trailer
    # (WI-1025: LLR-247's exit codes, driven exactly).
    bare = tmp_path / "bare.msg"
    bare.write_text("fix the widget\n", encoding="utf-8")
    good = tmp_path / "good.msg"
    good.write_text(_trailered("fix the widget") + "\n", encoding="utf-8")

    def check(msg, marked):
        env = {k: v for k, v in os.environ.items() if k != MARK}
        if marked:
            env[MARK] = SESSION
        return subprocess.run(
            [sys.executable, str(SCRIPTS / "check.py"), "--loop-trailer", str(msg)],
            capture_output=True,
            text=True,
            env=env,
            cwd=str(tmp_path),
        )

    refused = check(bare, marked=True)
    assert refused.returncode == 1, refused.stdout + refused.stderr
    assert "fix the widget" in refused.stderr, refused.stderr
    assert check(bare, marked=False).returncode == 0
    assert check(good, marked=True).returncode == 0


def test_marking_a_run_keeps_a_well_formed_inherited_marker_and_replaces_a_malformed_one():
    # One marker per run: an inherited well-formed marker is the same run and is
    # kept; a malformed one is replaced, and none at all is set (WI-1025: the
    # provenance body's clause, moved to LLR-247).
    kept = {MARK: SESSION}
    assert provenance.mark_loop_process(kept) == SESSION and kept[MARK] == SESSION
    for inherited in ("not a session!", None):
        env = {} if inherited is None else {MARK: inherited}
        marked = provenance.mark_loop_process(env)
        assert marked != inherited and env[MARK] == marked
        assert provenance.parse_loop_trailer(_trailered("fix", marked)) == marked


def test_the_trailer_joins_the_existing_trailer_block_git_reads(tmp_path):
    # Git reads trailers from the LAST paragraph only, so appending a new
    # paragraph after `WI: WI-401` would hide the WI trailer from every
    # `%(trailers)` reader the loop has. The writers' helper therefore extends
    # an existing block instead of starting a second one — checked with git's
    # own parser rather than with ours.
    root = git_repo(tmp_path)
    for message in ("close: WI-401\n\nbody\n\nWI: WI-401", "plain subject"):
        marked = provenance.with_loop_trailer(message, SESSION)
        parsed = subprocess.run(
            ["git", "-C", str(root), "interpret-trailers", "--parse"],
            input=marked,
            capture_output=True,
            encoding="utf-8",
        ).stdout
        assert "Loop-Session: {}".format(SESSION) in parsed
        if "WI:" in message:
            assert "WI: WI-401" in parsed, parsed
        assert provenance.parse_loop_trailer(marked) == SESSION
    # Unmarked and given no session, a message is left exactly as it was.
    assert provenance.with_loop_trailer("plain subject") == "plain subject"


def test_the_last_trailer_wins():
    message = "fix the widget\n\nLoop-Session: {}\nLoop-Session: {}\n".format(
        OTHER, SESSION
    )
    assert provenance.parse_loop_trailer(message) == SESSION
    assert provenance.loop_trailer_refusal(message, SESSION) is None
    refusal = provenance.loop_trailer_refusal(message, OTHER)
    assert refusal and "fix the widget" in refusal and SESSION in refusal


def test_a_missing_trailer_is_refused_naming_the_subject():
    for message in (
        "fix the widget\n\nWI: WI-401\n",
        "fix the widget",
        # Quoted in the body, not in the final trailer block: git does not
        # read it as a trailer, and neither does the floor.
        "fix the widget\n\nLoop-Session: {}\n\nmore words after it\n".format(SESSION),
    ):
        assert provenance.parse_loop_trailer(message) is None
        refusal = provenance.loop_trailer_refusal(message, SESSION)
        assert refusal and "fix the widget" in refusal, message
        assert "no Loop-Session trailer" in refusal


def test_a_malformed_trailer_is_refused_naming_the_subject():
    for value in ("", "two words", "-dash", "x" * 65):
        message = "fix the widget\n\nWI: WI-401\nLoop-Session: {}\n".format(value)
        assert provenance.parse_loop_trailer(message) is None, value
        for session in (SESSION, None):
            refusal = provenance.loop_trailer_refusal(message, session)
            assert refusal and "fix the widget" in refusal, value
            assert "malformed" in refusal, refusal
    # The LAST trailer is the one judged: a good one before a bad one is bad.
    message = "fix the widget\n\nLoop-Session: {}\nLoop-Session: bad value\n".format(
        SESSION
    )
    assert "malformed" in provenance.loop_trailer_refusal(message, SESSION)


def test_a_trailer_naming_another_session_is_refused_naming_the_subject():
    message = _trailered("fix the widget", OTHER)
    refusal = provenance.loop_trailer_refusal(message, SESSION)
    assert refusal and "fix the widget" in refusal and OTHER in refusal
    # Asked with no session (the merge slot, where a lane may span runs), any
    # well-formed trailer is the loop's.
    assert provenance.loop_trailer_refusal(message, None) is None
    assert provenance.loop_trailer_refusal(_trailered("fix", SESSION), SESSION) is None


# --- TC-242: the marker reaches every child the loop starts ---------------------

PRINT_MARKER = "import os; print(os.environ.get({!r}, '<ABSENT>'))".format(MARK)


def test_a_child_the_dispatcher_starts_sees_the_marker(tmp_path, capfd):
    root = claim_repo(tmp_path)
    (root / ".gitignore").write_text("out/\n", encoding="utf-8", newline="\n")
    _commit(root, "ignore the lock directory", when=T_CODE)
    assert MARK not in os.environ  # nothing inherited from this test's own shell
    seen = []

    def worker(r, branch, wi_id, args):
        child = subprocess.run(
            [sys.executable, "-c", PRINT_MARKER], capture_output=True, text=True
        )
        seen.append(child.stdout.strip())
        return 0

    args = dispatch_args(stall_limit=1)
    dispatch.run(root, args, worker=worker, tier="smoke")
    assert len(seen) == 1 and seen[0] != "<ABSENT>", seen
    assert provenance.parse_loop_trailer(_trailered("x", seen[0])) == seen[0]
    # The claim the dispatcher committed on the child's behalf names the same
    # session, so one run's marker and its commits cannot disagree.
    claim = _git(root, "log", "-1", "--format=%B", "--grep=^claim: ", "main")
    assert provenance.parse_loop_trailer(claim) == seen[0], claim


def dispatch_args(**kw):
    """The argparse surface `dispatch.run` reads (tests/test_dispatch.py's
    shape, copied per this suite's no-cross-test-import idiom)."""
    import argparse

    ns = argparse.Namespace(
        agent_cmd="stub-agent",
        session_timeout=0,
        no_session_echo=False,
        live_status=False,
        max_iterations=10,
        stall_limit=3,
        lanes=None,
        model="",
        model_map="",
        cmd_map="",
        prompt_map="",
        tier_map="",
        prefer_map="",
        wait_on_limit=0,
        limit_retry_fallback=3600,
    )
    for k, v in kw.items():
        setattr(ns, k, v)
    return ns


# The fake agent the loop's main entry launches: record the marker it was
# started with, commit one build carrying the trailer the session prompt asks
# for, and stop.
FAKE_AGENT = r"""
import argparse, os, pathlib, subprocess, sys
ap = argparse.ArgumentParser()
ap.add_argument("--control", required=True)
ap.add_argument("--model", default="")
ap.add_argument("-p", "--prompt", default="")
args, _ = ap.parse_known_args()
seen = os.environ.get("KIT_LOOP_SESSION", "<ABSENT>")
ctl = pathlib.Path(args.control)
with open(str(ctl / "marker-seen.txt"), "a", encoding="utf-8") as fh:
    fh.write(seen + "\n")
with open(str(ctl / "prompt.txt"), "w", encoding="utf-8") as fh:
    fh.write(args.prompt)
pathlib.Path("work.txt").write_text("built", encoding="utf-8")
subprocess.run(["git", "add", "work.txt"], check=True)
message = "build done\n\nWI: WI-201\nLoop-Session: " + seen
subprocess.run(["git", "commit", "-q", "-m", message], check=True)
sys.exit(0)
"""


def _loop_repo(tmp_path):
    """A worker-mode repo for one agent_loop.py session (tests/
    test_agent_loop_env.py's harness, copied per the no-cross-import idiom),
    returned as its lane worktree with `main` staying in the primary."""
    import csv

    repo = tmp_path / "repo"
    (repo / "docs" / "requirements").mkdir(parents=True)
    (repo / "docs" / "status.md").write_text(
        "# Status\n\n## Current State\n\n- nothing pending\n", encoding="utf-8"
    )
    (repo / "docs" / "run-phase").write_text("BUILD\n", encoding="utf-8")
    (repo / "docs" / "review-policy").write_text("0\n", encoding="utf-8")
    row = ["WI-201", "Scoped work for WI-201", "ws", "", "", "queued", "", ""]
    write_wi_registry(repo, [row + ["medium", "ordinary"]])
    (repo / ".gitignore").write_text("out/\n", encoding="utf-8")
    ctl = tmp_path / "control"
    ctl.mkdir()
    fake = tmp_path / "fake.py"
    fake.write_text(FAKE_AGENT, encoding="utf-8")
    cmd = '"{}" "{}" --control "{}" --model {{model}} -p {{prompt}}'.format(
        sys.executable, fake, ctl
    )
    rows = [
        ["Id", "Family", "Model", "Version", "Tier", "CmdTemplate", "Env", "Notes"],
        ["PROVA-BUILD-1", "PROVA", "builda", "1", "medium", cmd, "", ""],
    ]
    with open(
        str(repo / "docs" / "agents.csv"), "w", encoding="utf-8", newline=""
    ) as fh:
        csv.writer(fh).writerows(rows)
    (repo / "docs" / "agents-enabled").write_text("PROVA-BUILD-1\n", encoding="utf-8")
    for args in (
        ("init", "-q"),
        ("config", "user.email", "loop@example.com"),
        ("config", "user.name", "Loop Test"),
        ("config", "commit.gpgsign", "false"),
    ):
        _git(repo, *args)
    pin_autocrlf(repo)  # WI-461/WI-465; see conftest.pin_autocrlf
    _git(repo, "symbolic-ref", "HEAD", "refs/heads/main")
    declare_trunk(repo)
    hooks_on(repo)  # every route refuses a checkout without hooks
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "initial")
    # The worker records from its claimed lane (WI-960).
    repo = claim_on_trunk(lane_checkout(repo, "llm/train/t1"))
    return repo, ctl, cmd


def test_a_child_the_loops_main_entry_starts_sees_the_marker(tmp_path):
    repo, ctl, cmd = _loop_repo(tmp_path)
    assert MARK not in os.environ
    proc = run_py(
        [
            SCRIPTS / "agent_loop.py",
            "--root",
            repo,
            "--agent-cmd",
            cmd,
            "--pause",
            "0",
            "--model",
            "default-tier",
            "--max-iterations",
            "4",
            "--wi",
            "WI-201",
            "--train",
            "t1",
        ],
        cwd=repo,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    seen = (ctl / "marker-seen.txt").read_text(encoding="utf-8").split()
    assert len(seen) == 1 and seen[0] != "<ABSENT>", seen
    # The session is told the trailer it owes, with the value it must write.
    prompt = (ctl / "prompt.txt").read_text(encoding="utf-8")
    assert provenance.format_loop_trailer(seen[0]) in prompt
    # The loop's own telemetry commit names the same session.
    log = _git(repo, "log", "--format=%B%x1e", "llm/train/t1").split("\x1e")
    telemetry = [m for m in log if m.strip().startswith("telemetry:")]
    assert telemetry, log
    for message in telemetry:
        assert provenance.parse_loop_trailer(message) == seen[0], message
    # ...and the person's shell that launched it never held one.
    assert MARK not in os.environ


class _ReachedTheDials(Exception):
    """Raised by the stand-in dial resolver: the loop's main entry has passed
    the point where it marks its run, and nothing after it needs to run."""


def test_the_loops_main_entry_marks_its_process_only_outside_interactive_mode(
    tmp_path, monkeypatch
):
    """Implements: TC-242"""
    # An interactive sitting is a person at the keyboard, so the loop's main
    # entry leaves its process unmarked there and the sitting's commits read as
    # the person's. Driven in-process up to the dial resolver, the first step
    # after the marking, which reads the marker and stops the run. The
    # non-interactive launch is the control proving the stop lies past the
    # marking (its child-process side is the subprocess test above).
    loop = load_script("agent_loop")
    seen = []

    def stop_at_the_dials(args, docs):
        seen.append(os.environ.get(MARK))
        raise _ReachedTheDials

    monkeypatch.setattr(loop, "_utf8_console", lambda: None)
    monkeypatch.setattr(loop.kcommit_hooks, "hooks_refusal", lambda root: None)
    monkeypatch.setattr(loop.agent_common, "LAUNCHED_SCRIPTS_FINGERPRINT", "launch")
    monkeypatch.setattr(loop, "resolve_coordinator_dials", stop_at_the_dials)
    for flags, marked in ((["--interactive"], False), ([], True)):
        monkeypatch.delenv(MARK, raising=False)
        argv = ["agent_loop.py", "--root", str(tmp_path), *flags]
        monkeypatch.setattr(sys, "argv", argv)
        with pytest.raises(_ReachedTheDials):
            loop.main()
        assert (seen[-1] is not None) == marked, (flags, seen)
        assert (MARK in os.environ) == marked, flags


def test_the_launcher_scripts_never_set_the_marker():
    # The marker is set by the loop's own process, once per run. A launcher
    # that exported it would leave it in a PERSON's shell (the .command and
    # .sh launchers can be sourced), and every commit that person then made
    # would read as the loop's.
    launchers = sorted(SCRIPTS.glob("*.template.*")) + sorted(
        ROOT.glob("agent-resume.*")
    )
    assert len(launchers) >= 6, launchers
    for path in launchers:
        text = path.read_text(encoding="utf-8", errors="replace")
        assert MARK not in text, path


# --- TC-242: the merge ladder re-checks every commit in a lane's range ---------


def _closed_lane(tmp_path, monkeypatch, plumbing=True, loop=True):
    """A claimed lane holding one trailered build commit, then (optionally) a
    PLUMBING commit written with `commit-tree` and no trailer - the shape that
    never reaches a commit hook - then a trailered close into `complete/`.
    `loop` claims it under the marker, which is what makes it the LOOP's lane;
    the marker is gone again afterwards, so each test says who runs the slot."""
    root = claim_repo(tmp_path)
    if loop:
        monkeypatch.setenv(MARK, SESSION)
    assert integ.claim(root, "WI-401", "wi-401") == 0
    monkeypatch.delenv(MARK, raising=False)
    _git(root, "checkout", "-q", "wi-401")
    (root / "a.txt").write_text("a\n", encoding="utf-8", newline="\n")
    _commit(root, _trailered("WI-401: build"), when=T_CODE)
    if plumbing:
        (root / "b.txt").write_text("b\n", encoding="utf-8", newline="\n")
        _git(root, "add", "-A")
        tree = _git(root, "write-tree").strip()
        sha = _git(
            root,
            "commit-tree",
            tree,
            "-p",
            "HEAD",
            "-m",
            "plumbing: the unmarked write",
        ).strip()
        _git(root, "update-ref", "refs/heads/wi-401", sha)
    src = "docs/work/active/wi-401/WI-401-widget.md"
    dest = root / "docs" / "work" / "complete" / "WI-401-widget.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    _git(root, "mv", src, "docs/work/complete/WI-401-widget.md")
    _commit(root, _trailered("close: WI-401 -> complete"), when=T_VERDICT)
    _git(root, "checkout", "-q", "main")
    return root


def test_the_merge_ladder_refuses_a_lane_holding_an_unmarked_plumbing_commit(
    tmp_path, monkeypatch
):
    root = _closed_lane(tmp_path, monkeypatch)
    head = _rev(root, "HEAD")
    monkeypatch.setenv(MARK, SESSION)  # the slot runs inside the loop

    refusal = integ._loop_trailer_refusal(root, "wi-401")
    assert refusal and "plumbing: the unmarked write" in refusal, refusal
    assert "no Loop-Session trailer" in refusal
    merged = integ.integrate_one(root, "wi-401", "smoke")
    assert merged and "plumbing: the unmarked write" in merged, merged
    assert _rev(root, "HEAD") == head  # nothing merged


def test_the_merge_ladder_admits_a_lane_whose_every_commit_is_marked(
    tmp_path, monkeypatch
):
    root = _closed_lane(tmp_path, monkeypatch, plumbing=False)
    monkeypatch.setenv(MARK, SESSION)
    assert integ._loop_trailer_refusal(root, "wi-401") is None


def test_a_slot_run_by_a_person_judges_a_loop_lane_too(tmp_path, monkeypatch):
    # No marker in the slot's own process, and the rung is armed anyway: the
    # slot sees commits, not processes, and hooks are opt-in, so the slot is
    # the one place the floor always runs. A loop lane's commits are judged
    # whoever merges it; a person's commit belongs in the person's own lane.
    root = _closed_lane(tmp_path, monkeypatch)
    refusal = integ._loop_trailer_refusal(root, "wi-401")
    assert refusal and "plumbing: the unmarked write" in refusal, refusal


def test_a_person_s_own_lane_is_not_judged_whoever_merges_it(tmp_path, monkeypatch):
    # Claimed and built by a person, and nothing of the loop's in it: neither
    # the claim nor any commit a loop writer makes carries the trailer. Its
    # commits were never the loop's, with or without the marker at the slot.
    root = _closed_lane(tmp_path, monkeypatch, loop=False)
    assert integ._loop_trailer_refusal(root, "wi-401") is None
    monkeypatch.setenv(MARK, SESSION)
    assert integ._loop_trailer_refusal(root, "wi-401") is None


def _loop_writer_commit(root, when):
    """A commit one of the loop's own writers makes INTO a lane - a session's
    telemetry - carrying the loop's trailer."""
    log = root / "docs" / "iteration" / "001-test.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text("# phase: BUILD\n", encoding="utf-8", newline="\n")
    _commit(root, _trailered("telemetry: session 001 iteration log"), when=when)


def test_a_lane_the_loop_later_builds_is_judged_from_its_first_marked_loop_commit(
    tmp_path, monkeypatch
):
    # Claimed and started by a person (its unmarked plumbing commit), then built
    # by the loop: the first marked loop-writer commit makes the lane the
    # loop's. What came before it is the migration window, exempt from the
    # trailer rung (never from the held-status rung); what comes after is judged.
    root = _closed_lane(tmp_path, monkeypatch, loop=False)
    _git(root, "checkout", "-q", "wi-401")
    _loop_writer_commit(root, T_LATER)
    _git(root, "checkout", "-q", "main")
    assert integ._loop_trailer_refusal(root, "wi-401") is None

    _git(root, "checkout", "-q", "wi-401")
    (root / "after.txt").write_text("after\n", encoding="utf-8", newline="\n")
    _commit(root, "a person's commit inside the loop's lane", when=T_LATER + 1)
    _git(root, "checkout", "-q", "main")
    refusal = integ._loop_trailer_refusal(root, "wi-401")
    assert refusal and "a person's commit inside the loop's lane" in refusal
    assert "plumbing: the unmarked write" not in refusal  # the window's own


# --- TC-242: an attended re-claim closes a loop lane's trailer window ---------
# The attended coordinator's first commit in a lane a headless leg marked is
# an empty, unmarked commit whose subject names the lane in the re-claim form.
# The trailer rung judges no commit after it, until a loop writer marks the
# lane again; every other rung judges the lane as before.

RECLAIM = "reclaim: wi-401 (attended)"  # the literal the recipe once wrote


def _lane(home, monkeypatch, loop=True, trunk=None):
    """WI-401 claimed (under the marker when `loop`) and checked out on its
    lane, the marker gone again. `trunk` writes files committed on trunk
    before the claim."""
    home.mkdir(parents=True, exist_ok=True)
    root = claim_repo(home)
    if trunk:
        trunk(root)
        _commit(root, "the trunk's own files", when=T_BASE)
    if loop:
        monkeypatch.setenv(MARK, SESSION)
    assert integ.claim(root, "WI-401", "wi-401") == 0
    monkeypatch.delenv(MARK, raising=False)
    _git(root, "checkout", "-q", "wi-401")
    return root


def _work(root, message, name="work.txt"):
    """A file-changing porcelain commit on the lane; returns its sha."""
    path = root / name
    path.write_text(message + "\n", encoding="utf-8", newline="\n")
    _commit(root, message)
    return _rev(root, "HEAD")


def _reclaim(root, message=None):
    """A re-claim written the way the recipe writes it: unmarked and empty."""
    subject = provenance.reclaim_subject("wi-401")
    _git(root, "commit", "-q", "--allow-empty", "-m", message or subject)
    return _rev(root, "HEAD")


def _judged(root):
    """The trailer rung's answer on the lane, read from trunk."""
    _git(root, "checkout", "-q", "main")
    return integ._loop_trailer_refusal(root, "wi-401")


def _refused_naming(refusal, subject, sha):
    assert refusal and subject in refusal and sha[:10] in refusal, refusal


def test_a_reclaim_closes_a_marked_claims_window_for_the_commits_after_it(
    tmp_path, monkeypatch
):
    root = _lane(tmp_path / "after", monkeypatch)
    _reclaim(root)
    _work(root, "an attended commit")
    assert _judged(root) is None

    root = _lane(tmp_path / "before", monkeypatch)
    sha = _work(root, "an attended commit")
    _reclaim(root)
    _refused_naming(_judged(root), "an attended commit", sha)


def test_a_lane_marked_by_a_sitting_is_judged_from_its_telemetry_and_a_reclaim_clears_it(
    tmp_path, monkeypatch
):
    root = _lane(tmp_path / "open", monkeypatch, loop=False)
    _loop_writer_commit(root, T_LATER)
    sha = _work(root, "an attended commit")
    _refused_naming(_judged(root), "an attended commit", sha)

    root = _lane(tmp_path / "closed", monkeypatch, loop=False)
    _loop_writer_commit(root, T_LATER)
    _reclaim(root)
    _work(root, "an attended commit")
    assert _judged(root) is None


def test_a_reclaim_carrying_a_trailer_or_naming_another_branch_is_not_one(
    tmp_path, monkeypatch
):
    subject = provenance.reclaim_subject("wi-401")
    # A well-formed trailer: the forged re-claim passes the rung itself, and
    # the window stays open for the commit after it.
    root = _lane(tmp_path / "trailered", monkeypatch)
    _reclaim(root, _trailered(subject))
    sha = _work(root, "an attended commit")
    _refused_naming(_judged(root), "an attended commit", sha)
    # A malformed trailer, empty or outside the session grammar: a trailer
    # all the same, so the re-claim itself is refused, malformed.
    for name, value in (("empty", ""), ("grammar", "not/a/session")):
        root = _lane(tmp_path / name, monkeypatch)
        sha = _reclaim(root, "{}\n\nLoop-Session: {}".format(subject, value))
        _work(root, "an attended commit")
        refusal = _judged(root)
        _refused_naming(refusal, subject, sha)
        assert "malformed" in refusal, refusal
    # Another branch's subject: refused itself, for carrying no trailer.
    root = _lane(tmp_path / "other", monkeypatch)
    sha = _reclaim(root, provenance.reclaim_subject("wi-999"))
    _work(root, "an attended commit")
    refusal = _judged(root)
    _refused_naming(refusal, "reclaim: wi-999 (attended)", sha)
    assert "no Loop-Session trailer" in refusal, refusal
    # The control: the genuine re-claim admits the commit after it.
    root = _lane(tmp_path / "genuine", monkeypatch)
    _reclaim(root)
    _work(root, "an attended commit")
    assert _judged(root) is None


def test_a_reclaim_subject_on_a_commit_that_changes_the_tree_or_merges_is_refused_naming_it(
    tmp_path, monkeypatch
):
    subject = provenance.reclaim_subject("wi-401")
    root = _lane(tmp_path / "changed", monkeypatch)
    forged = _work(root, subject, name="forged.txt")
    after = _work(root, "an attended commit")
    _refused_naming(_judged(root), subject, forged)
    window, _refusal = integ._loop_window(root, "wi-401")
    assert after in [record[0] for record in window]  # the window stayed open

    root = _lane(tmp_path / "merge", monkeypatch)
    # Two parents, the tree its first parent's: the second is an older trunk
    # commit, so the merge brings nothing into the lane's range.
    tree = _rev(root, "HEAD^{tree}")
    forged = _git(
        root, "commit-tree", tree, "-p", "HEAD", "-p", "main~1", "-m", subject
    ).strip()
    assert len(_git(root, "rev-list", "--parents", "-1", forged).split()) == 3
    _git(root, "reset", "-q", "--hard", forged)
    after = _work(root, "an attended commit")
    _refused_naming(_judged(root), subject, forged)
    window, _refusal = integ._loop_window(root, "wi-401")
    assert after in [record[0] for record in window]

    root = _lane(tmp_path / "genuine", monkeypatch)
    _reclaim(root)
    _work(root, "an attended commit")
    assert _judged(root) is None


def test_a_marked_loop_writer_commit_after_a_reclaim_reopens_the_window(
    tmp_path, monkeypatch
):
    root = _lane(tmp_path / "reopened", monkeypatch)
    _reclaim(root)
    _loop_writer_commit(root, T_LATER)
    sha = _work(root, "an attended commit")
    _refused_naming(_judged(root), "an attended commit", sha)

    root = _lane(tmp_path / "closed", monkeypatch)
    _reclaim(root)
    _work(root, "an attended commit")
    assert _judged(root) is None


def test_a_reclaim_met_while_the_window_is_closed_changes_nothing(
    tmp_path, monkeypatch
):
    """Implements: TC-242"""
    # A second re-claim, met after the first closed the window, neither
    # re-opens it nor is judged: the attended commit after both still passes.
    root = _lane(tmp_path / "twice", monkeypatch)
    _reclaim(root)
    _reclaim(root)
    _work(root, "an attended commit")
    assert _judged(root) is None


def test_the_claim_and_the_mint_take_their_trailer_from_the_one_commit_helper(
    tmp_path, monkeypatch
):
    """Implements: TC-242"""
    # Under the marker, the claim's and the mint's commits are both built by
    # the bookkeeping commit's one object writer, and the commit it writes is
    # the one that carries the trailer.
    root = _station_repo(tmp_path)
    monkeypatch.setenv(MARK, SESSION)
    bk = integ.bookkeeping
    assert intake.bookkeeping is bk
    real = bk._commit_object
    built = []

    def spy(*args, **kwargs):
        sha = real(*args, **kwargs)
        built.append(sha)
        return sha

    monkeypatch.setattr(bk, "_commit_object", spy)
    assert integ.claim(root, "WI-401", "wi-401") == 0
    minted, refusal = intake.mint_gap_rows(root, [GAP])
    assert refusal is None and minted, refusal
    assert len(built) == 2, built
    for sha in built:
        assert provenance.parse_loop_trailer(_message(root, sha)) == SESSION


def test_a_lane_never_marked_stays_a_persons(tmp_path, monkeypatch):
    # The trailer rung's window only: a held rung reads no window, and a
    # re-claimed lane's held acceptances are the lane rule's
    # (tests/test_held_status_git.py).
    root = _lane(tmp_path / "person", monkeypatch, loop=False)
    _reclaim(root)
    _work(root, "an attended commit")
    assert _judged(root) is None
    assert integ._loop_window(root, "wi-401") == (None, None)


def test_a_reclaim_written_literally_by_wi_917s_recipe_is_read_as_a_composed_one(
    tmp_path, monkeypatch
):
    assert provenance.reclaim_subject("wi-401") == RECLAIM
    for name, message in (("literal", RECLAIM), ("composed", None)):
        root = _lane(tmp_path / name, monkeypatch)
        _reclaim(root, message)
        _work(root, "an attended commit")
        assert _judged(root) is None, name

    # The missed re-claim, replayed: the re-claim is written on the last
    # headless commit and the attended commit rebased onto it.
    root = _lane(tmp_path / "replay", monkeypatch)
    _loop_writer_commit(root, T_LATER)
    last = _rev(root, "HEAD")
    sha = _work(root, "an attended commit")
    _refused_naming(_judged(root), "an attended commit", sha)
    tree = _rev(root, last + "^{tree}")
    reclaim = _git(root, "commit-tree", tree, "-p", last, "-m", RECLAIM).strip()
    _git(root, "rebase", "-q", "--onto", reclaim, last, "wi-401")
    assert _judged(root) is None


def test_the_reclaim_subject_is_no_loop_writer_subject_and_no_claim_subject():
    for branch in ("wi-401", "main", "lane.x"):
        subject = provenance.reclaim_subject(branch)
        assert not provenance.loop_writer_commit(_trailered(subject), branch)
        assert not subject.startswith("claim: ")
        assert not subject.endswith(" -> active/{} (bookkeeping)".format(branch))


# --- TC-242: a claim log git cannot read is a refusal, never a person's lane ---

CLAIM_SUFFIX = " -> active/wi-401 (bookkeeping)"


def _claim_only_lane(tmp_path, monkeypatch):
    """A lane whose only loop mark is its claim: claimed under the marker, then
    an unmarked commit and an unmarked close, and no loop-writer commit. Read
    without its claim, it is a person's lane."""
    root = claim_repo(tmp_path)
    monkeypatch.setenv(MARK, SESSION)
    assert integ.claim(root, "WI-401", "wi-401") == 0
    monkeypatch.delenv(MARK, raising=False)
    _git(root, "checkout", "-q", "wi-401")
    (root / "a.txt").write_text("a\n", encoding="utf-8", newline="\n")
    _commit(root, "WI-401: unmarked build", when=T_CODE)
    (root / "docs" / "work" / "complete").mkdir(parents=True, exist_ok=True)
    src = "docs/work/active/wi-401/WI-401-widget.md"
    _git(root, "mv", src, "docs/work/complete/WI-401-widget.md")
    _commit(root, "close: WI-401 -> complete", when=T_VERDICT)
    _git(root, "checkout", "-q", "main")
    return root


def _claim_read_answers(monkeypatch, answer):
    """Answer the claim reader's log read alone with `answer`: a `log` whose
    grep is wi-401's claim suffix and whose format is not `claim_base`'s
    `%H%x09%s`. Every other git call runs for real."""
    real = ac.git

    def git(root, *args):
        claim_read = (
            args[:1] == ("log",)
            and "--grep=" + CLAIM_SUFFIX in args
            and "--format=%H%x09%s" not in args
        )
        return answer if claim_read else real(root, *args)

    monkeypatch.setattr(ac, "git", git)


def test_an_unreadable_claim_log_is_refused_by_the_trailer_rung_naming_the_read(
    tmp_path, monkeypatch
):
    root = _claim_only_lane(tmp_path, monkeypatch)
    head = _rev(root, "HEAD")
    _claim_read_answers(monkeypatch, (128, "fatal: bad object"))
    refusal = integ._loop_trailer_refusal(root, "wi-401")
    assert refusal and "--grep" in refusal and "nothing was merged" in refusal
    assert "exit 128" in refusal and "fatal: bad object" in refusal
    merged = integ.integrate_one(root, "wi-401", "smoke")
    assert merged and "--grep" in merged, merged
    assert _rev(root, "HEAD") == head  # nothing merged


@pytest.mark.parametrize(
    "out",
    [
        "no-sha-record\x1e",
        "not-a-sha\x00claim: WI-401" + CLAIM_SUFFIX + "\x1e",
    ],
    ids=["no-nul", "not-a-sha"],
)
def test_an_unparseable_claim_record_is_unreadable_never_unclaimed(
    tmp_path, monkeypatch, out
):
    root = _claim_only_lane(tmp_path, monkeypatch)
    _claim_read_answers(monkeypatch, (0, out))
    claimed, why = ac.loop_claimed(root, "wi-401", _rev(root, "HEAD"))
    assert claimed is None and "unparseable" in why
    refusal = integ._loop_trailer_refusal(root, "wi-401")
    assert refusal and "unparseable" in refusal and "nothing was merged" in refusal


def _claim_history(tmp_path, messages):
    """A trunk whose first-parent line holds `messages`, oldest first."""
    git_repo(tmp_path)
    for n, message in enumerate(messages):
        (tmp_path / "f{}.txt".format(n)).write_text(str(n), encoding="utf-8")
        _commit(tmp_path, message, when=T_CODE + n)
    return tmp_path


CLAIM_401 = "claim: WI-401" + CLAIM_SUFFIX
CLAIM_402 = "claim: WI-402 -> active/wi-402 (bookkeeping)"
READABLE_LOGS = {
    "a marked newest claim": ([_trailered(CLAIM_401)], True),
    "an unmarked newest claim": ([CLAIM_401], False),
    "a malformed-trailer newest claim": (
        [CLAIM_401 + "\n\nLoop-Session: not a session!"],
        False,
    ),
    "an older marked claim under a newer unmarked one": (
        [_trailered(CLAIM_401), CLAIM_401],
        False,
    ),
    "no claim": (["unrelated work"], False),
    "another branch's marked claim": ([_trailered(CLAIM_402)], False),
}


@pytest.mark.parametrize("case", sorted(READABLE_LOGS))
def test_the_claim_reader_answers_as_before_on_a_readable_log(tmp_path, case):
    # A pin: on a readable log the reading is the slot's as it stood.
    messages, claimed = READABLE_LOGS[case]
    root = _claim_history(tmp_path, messages)
    assert ac.loop_claimed(root, "wi-401", _rev(root, "HEAD")) == (claimed, None)


def test_the_slot_and_the_launcher_share_one_claim_reader():
    from overnight_legs_fixtures import load_launcher

    assert not hasattr(integ, "_loop_claimed")
    assert not hasattr(load_launcher(), "lane_claimed")


# --- TC-242: every loop writer's message carries the trailer -------------------

STUB_TRUNK_STEP = (
    'import pathlib\npathlib.Path("regenerated.txt").write_text("fresh\\n")\n'
)
STUB_CHECK_GREEN = 'print("  PASS  format           0.1s")\n'


def _station_repo(tmp_path):
    """WI-401 queued on a trunk whose lane refresh runs stand-in harness
    scripts (tests/test_integrate_station.py's `station_repo` shape, copied per
    the no-cross-import idiom): everything the slot reads is real."""
    root = claim_repo(tmp_path)
    (root / ".gitignore").write_text("out/\n", encoding="utf-8", newline="\n")
    (root / "docs" / "stack.ini").write_text(
        "[product]\ntest = {py} -m pytest -q\n" + MARKER_DECLARATION,
        encoding="utf-8",
        newline="\n",
    )
    declare_generated(root)
    (root / "docs" / "review-policy").write_text("0\n", encoding="utf-8", newline="\n")
    scripts = root / "scripts"
    scripts.mkdir(exist_ok=True)
    (scripts / "trunk_step.py").write_text(STUB_TRUNK_STEP, encoding="utf-8")
    (scripts / "check.py").write_text(STUB_CHECK_GREEN, encoding="utf-8")
    _commit(root, "chore: the stub harness and the declared checks", when=T_CODE)
    return root


def test_the_claim_refresh_merge_and_mint_writers_carry_the_trailer(
    tmp_path, monkeypatch
):
    root = _station_repo(tmp_path)
    monkeypatch.setenv(MARK, SESSION)

    # The claim.
    assert integ.claim(root, "WI-401", "wi-401") == 0
    assert provenance.parse_loop_trailer(_message(root, "HEAD")) == SESSION
    # A session's own lane work, as the prompt tells it to write it.
    wt, err = integ.lane_worktree(root, "wi-401")
    assert err is None, err
    (wt / "wi-401.txt").write_text("1\n", encoding="utf-8", newline="\n")
    src = wt / "docs" / "work" / "active" / "wi-401" / "WI-401-widget.md"
    dst = wt / "docs" / "work" / "complete" / "WI-401-widget.md"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(
        src.read_text(encoding="utf-8").replace('specref = "seed.txt"\n', ""),
        encoding="utf-8",
        newline="\n",
    )
    _git(wt, "rm", "-q", "docs/work/active/wi-401/WI-401-widget.md")
    _commit(wt, _trailered("WI-401: build + close"), when=T_VERDICT)

    # The refresh: the trailer rides beside Checks-Passed, which still verifies.
    sha, refusal = integ.refresh(root, "wi-401", "smoke")
    assert refusal is None, refusal
    assert provenance.parse_loop_trailer(_message(root, sha)) == SESSION
    assert integ.refresh_passed_checks(root, "wi-401", sha)
    # ...and the slot reads it as one of the loop's own writers' commits, the
    # mark that makes a lane the loop's.
    assert integ._marked_loop_writer(_message(root, sha), "wi-401")

    # The merge.
    assert integ.integrate_one(root, "wi-401", "smoke") is None
    merge = _git(root, "log", "-1", "--merges", "--format=%B", "main")
    assert merge.startswith("integrate: merge wi-401"), merge
    assert provenance.parse_loop_trailer(merge) == SESSION

    # The mint's bookkeeping commit.
    minted, refusal = intake.mint_gap_rows(root, [GAP])
    assert refusal is None and minted, refusal
    assert provenance.parse_loop_trailer(_message(root, "HEAD")) == SESSION


def test_the_handback_close_and_telemetry_writers_carry_the_trailer(
    tmp_path, monkeypatch
):
    root = claim_repo(tmp_path)
    assert integ.claim(root, "WI-401", "wi-401") == 0
    wt, err = integ.lane_worktree(root, "wi-401")
    assert err is None, err
    (wt / "half-built.txt").write_text("residue\n", encoding="utf-8", newline="\n")
    monkeypatch.setenv(MARK, SESSION)

    tip = _rev(root, "wi-401")
    closed, refusal = handback.close_partial(root, "wi-401", "the lane stopped")
    assert refusal is None and closed == ["WI-401"], refusal
    written = _git(root, "log", "--format=%B%x1e", tip + "..wi-401").split("\x1e")
    written = [m for m in written if m.strip()]
    assert len(written) == 2, written  # the residue, then the partial close
    for message in written:
        assert provenance.parse_loop_trailer(message) == SESSION, message
        assert integ._marked_loop_writer(message, "wi-401"), message

    # The quarantine, driven for real: the residue left a product file on the
    # lane, which is what a failing close reverts.
    tip = _rev(root, "wi-401")
    assert handback.quarantine(root, "wi-401", "checks exit 1") is None
    message = _message(root, "wi-401")
    assert _rev(root, "wi-401") != tip
    assert message.startswith("handback: revert wi-401 to a checks-inert artefact")
    assert provenance.parse_loop_trailer(message) == SESSION
    assert integ._marked_loop_writer(message, "wi-401"), message

    # The mechanical adjudication close composes its subject through the one
    # shared composer, which is what `close_adjudication` commits.
    message = provenance.with_loop_trailer(
        handback.mechanical_close_subject("WI-401") + "\n\nWI: WI-401", SESSION
    )
    assert integ._marked_loop_writer(message, "wi-401"), message

    log = root / "docs" / "iteration" / "001-test.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text("# phase: BUILD\n", encoding="utf-8", newline="\n")
    head = _rev(root, "HEAD")
    assert ac.commit_telemetry(root, "001", "iteration log", [log]) is None
    assert _rev(root, "HEAD") != head
    message = _message(root, "HEAD")
    assert message.startswith("telemetry: session 001")
    assert provenance.parse_loop_trailer(message) == SESSION
    assert integ._marked_loop_writer(message, "wi-401")


def test_a_refused_telemetry_commit_is_reported(tmp_path, monkeypatch, capsys):
    skip_without_env_gates("posix-shell", "git")
    root = git_repo(tmp_path)
    hooks = tmp_path / "veto-hooks"
    hooks.mkdir()
    veto = hooks / "pre-commit"
    veto.write_text(
        "#!/bin/sh\necho 'vetoed by the test hook' >&2\nexit 1\n",
        encoding="utf-8",
        newline="\n",
    )
    veto.chmod(veto.stat().st_mode | stat.S_IEXEC)
    _git(root, "config", "core.hooksPath", str(hooks).replace("\\", "/"))
    log = root / "docs" / "iteration" / "001-test.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text("# phase: BUILD\n", encoding="utf-8", newline="\n")
    monkeypatch.setenv(MARK, SESSION)
    head = _rev(root, "HEAD")

    refusal = ac.commit_telemetry(root, "001", "iteration log", [log])
    assert refusal and "vetoed by the test hook" in refusal, refusal
    assert "telemetry commit skipped" in capsys.readouterr().err
    assert _rev(root, "HEAD") == head
    assert _git(root, "diff", "--cached", "--name-only").strip() == ""  # unstaged
    assert log.is_file()  # left exactly as found


# --- TC-243: loop commits that changed a held status, found in history ----------


def _write(root, rel, text):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def _dial(value):
    return '[authority]\noperator_accepts_through = "{}"\n'.format(value)


def _rows(table, **statuses):
    return "".join(
        '[{}.{}]\nstatus = "{}"\n\n'.format(table, rid.replace("_", "-"), status)
        for rid, status in statuses.items()
    )


def _bare(root):
    root.mkdir(parents=True, exist_ok=True)
    for args in (
        ("init", "-q"),
        ("config", "user.email", "t@example.com"),
        ("config", "user.name", "T"),
        ("config", "commit.gpgsign", "false"),
    ):
        _git(root, *args)
    pin_autocrlf(root)
    _git(root, "symbolic-ref", "HEAD", "refs/heads/main")
    return root


def _commit_all(root, message, when):
    _commit(root, message, when=when)
    return _rev(root, "HEAD")


def _history(tmp_path):
    """Three trunk commits after a seed, and a merged lane:

    c1  trailer   B-01 Drafted -> Accepted   Boundary, held by its dial
    c2  trailer   IF-001 Drafted -> Accepted  Arch, released by its dial
    c3  none      B-01 Accepted -> Drafted   held, but a person's commit
    l1  trailer   B-01 Drafted -> Accepted   inside a lane, merged by m
    m   trailer   the --no-ff merge of the lane: its changes are l1's
    """
    root = _bare(tmp_path / "history")
    _write(root, POLICY, _dial("DevStg-Boundary"))
    _write(root, FRAME, _rows("boundary", B_01="Drafted"))
    _write(root, INTERFACES, _rows("interface", IF_001="Drafted"))
    shas = {"seed": _commit_all(root, "seed: the frame", T_BASE)}
    _write(root, FRAME, _rows("boundary", B_01="Accepted"))
    shas["c1"] = _commit_all(root, _trailered("loop: accept B-01"), T_BASE + 1)
    _write(root, INTERFACES, _rows("interface", IF_001="Accepted"))
    shas["c2"] = _commit_all(root, _trailered("loop: accept IF-001"), T_BASE + 2)
    _write(root, FRAME, _rows("boundary", B_01="Drafted"))
    shas["c3"] = _commit_all(root, "owner: reopen B-01", T_BASE + 3)
    _git(root, "checkout", "-q", "-b", "lane")
    _write(root, FRAME, _rows("boundary", B_01="Accepted"))
    shas["l1"] = _commit_all(root, _trailered("lane: accept B-01"), T_BASE + 4)
    _git(root, "checkout", "-q", "main")
    _write(root, "notes.txt", "trunk moved\n")
    shas["c4"] = _commit_all(root, "owner: a note", T_BASE + 5)
    _git(
        root,
        "merge",
        "-q",
        "--no-ff",
        "-m",
        _trailered("integrate: merge lane"),
        "lane",
    )
    shas["m"] = _rev(root, "HEAD")
    return root, shas


def test_each_loop_commit_that_changed_a_held_status_is_reported_once(tmp_path):
    root, shas = _history(tmp_path)
    findings = ctraj.loop_held_status_findings(root)
    assert len(findings) == 2, findings
    by_commit = {sha: [f for f in findings if sha[:10] in f] for sha in shas.values()}
    for name in ("c1", "l1"):
        hit = by_commit[shas[name]]
        assert len(hit) == 1, (name, findings)
        assert "B-01" in hit[0] and "DevStg-Boundary" in hit[0], hit[0]
    for name in ("seed", "c2", "c3", "c4", "m"):
        assert by_commit[shas[name]] == [], (name, findings)
    # The harness reports them, warn-only: the exit code does not move.
    proc = run_py([SCRIPTS / "check_trajectory.py", "--root", root], cwd=root)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    for line in findings:
        assert line in proc.stderr, proc.stderr


def test_raising_the_dial_later_does_not_change_an_earlier_verdict(tmp_path):
    root, shas = _history(tmp_path)
    before = ctraj.loop_held_status_findings(root)
    # Every rung held from here on: c2's Arch change would now be held, but c2
    # is judged against the dial ITS OWN tree declared.
    _write(root, POLICY, _dial("DevStg-Release"))
    _commit_all(root, _trailered("loop: raise the dial"), T_LATER)
    assert ctraj.loop_held_status_findings(root) == before


def test_a_root_commit_is_compared_with_the_empty_tree(tmp_path):
    root = _bare(tmp_path / "rooted")
    _write(root, POLICY, _dial("DevStg-Boundary"))
    _write(root, FRAME, _rows("boundary", B_01="Accepted"))
    sha = _commit_all(root, _trailered("loop: the first frame"), T_BASE)
    findings = ctraj.loop_held_status_findings(root)
    assert len(findings) == 1 and sha[:10] in findings[0], findings
    assert "B-01" in findings[0] and "DevStg-Boundary" in findings[0]


def test_a_commit_with_no_dial_is_judged_most_held_and_warns_nothing(tmp_path, capsys):
    root = _bare(tmp_path / "undialled")
    _write(root, POLICY, "[policies]\nreview_rounds = 0\n")
    _write(root, INTERFACES, _rows("interface", IF_001="Drafted"))
    _commit_all(root, "seed", T_BASE)
    _write(root, INTERFACES, _rows("interface", IF_001="Accepted"))
    no_dial = _commit_all(root, _trailered("loop: accept IF-001"), T_BASE + 1)
    # A retired ordinal reads as most-held too: no reader translates it (D11),
    # and translating `1` to DevStg-Boundary would release Arch.
    _write(root, POLICY, "[authority]\noperator_accepts_through = 1\n")
    _write(root, INTERFACES, _rows("interface", IF_001="Drafted"))
    legacy = _commit_all(root, _trailered("loop: reopen IF-001"), T_BASE + 2)
    capsys.readouterr()

    findings = ctraj.loop_held_status_findings(root)
    assert len(findings) == 2, findings
    assert any(no_dial[:10] in f for f in findings)
    assert any(legacy[:10] in f for f in findings)
    assert all("DevStg-Arch" in f and "IF-001" in f for f in findings)
    out = capsys.readouterr()
    assert out.out == "" and out.err == "", out


def test_the_dial_comparison_holds_every_rung_at_or_below_it():
    rungs = ladder.STAGE_ORDER
    for i, dial in enumerate(rungs):
        for j, rung in enumerate(rungs):
            assert authority.holds_under(dial, rung) is (j <= i), (dial, rung)
    for rung in rungs:
        assert authority.holds_under(kitstage.BELOW, rung) is False, rung
    # The two unreadable ends fail toward the operator.
    assert authority.holds_under(ladder.STAGE_NEEDS, "DevStg-Nowhere") is True
    assert authority.holds_under("devstg-needs", ladder.STAGE_RELEASE) is True
    assert authority.holds_under(ladder.STAGE_RELEASE, None) is True


def test_the_dial_is_read_from_a_parsed_policy_and_fails_toward_most_held(capsys):
    def table(**att):
        return {"authority": att}

    read = authority.dial_from_config
    for rung in list(ladder.STAGE_ORDER) + [kitstage.BELOW]:
        assert read(table(operator_accepts_through=rung)) == rung
    most = ladder.STAGE_RELEASE
    for policy in (
        {},
        {"authority": "not a table"},
        table(),
        table(operator_accepts_through=1),
        table(operator_accepts_through="devstg-arch"),
        table(human_ratification_through="DevStg-Arch"),
        None,
    ):
        assert read(policy) == most, policy
    out = capsys.readouterr()
    assert out.out == "" and out.err == "", out


def test_the_rung_map_names_every_off_spine_status_registry():
    """Implements: TC-241"""
    # The assumptions registry joins the frame at DevStg-Boundary; the shared
    # coordinator re-exports the one table rather than keeping a copy.
    assert authority.ACCEPTANCE_RUNGS["assumptions"] == ladder.STAGE_BOUNDARY
    assert authority.ACCEPTANCE_RUNGS["external"] == ladder.STAGE_BOUNDARY
    assert ac.ACCEPTANCE_RUNGS is authority.ACCEPTANCE_RUNGS
    assert ac.SPINE_ACCEPTANCE_RUNGS is authority.SPINE_ACCEPTANCE_RUNGS


# --- the review's rulings: the needs' rung, and one meaning of the live dial ----

NEEDS = "docs/requirements/stakeholder-needs.toml"


def test_needs_and_stakeholder_statuses_are_held_at_the_needs_rung(tmp_path):
    # The needs file carries the needs (a spine tier) and the stakeholder list
    # (an off-spine one), both accepted at DevStg-Needs. Each move is reported
    # once where that rung is held, although both walks read the one file, and
    # nothing is reported where the dial holds nothing.
    for dial, held in (("DevStg-Needs", True), ("DevStg-Below", False)):
        root = _bare(tmp_path / dial)
        _write(root, POLICY, _dial(dial))
        _write(
            root,
            NEEDS,
            _rows("need", SN_001="Drafted") + _rows("stakeholder", STK_01="Drafted"),
        )
        _commit_all(root, "seed: the needs", T_BASE)
        _write(
            root,
            NEEDS,
            _rows("need", SN_001="Accepted") + _rows("stakeholder", STK_01="Accepted"),
        )
        sha = _commit_all(root, _trailered("loop: accept the needs"), T_BASE + 1)
        findings = ctraj.loop_held_status_findings(root)
        if not held:
            assert findings == [], findings
            continue
        assert len(findings) == 2, findings
        assert sum("SN-001" in f for f in findings) == 1, findings
        assert sum("STK-01" in f for f in findings) == 1, findings
        assert all(sha[:10] in f and "DevStg-Needs" in f for f in findings)


def test_the_needs_file_is_read_at_the_needs_rung_by_the_authority_alone():
    # The authority judgement reads both of the needs file's tiers at
    # DevStg-Needs; the mint's own table, which decides which Drafted rows a
    # merge hands an adjudicator, is left exactly as it was.
    assert authority.rung_for(NEEDS) == ladder.STAGE_NEEDS
    assert authority.rung_for("docs/requirements/stakeholder-needs") == (
        ladder.STAGE_NEEDS
    )
    assert "docs/requirements/stakeholder-needs" not in authority.SPINE_ACCEPTANCE_RUNGS


def test_the_live_dial_reads_the_current_spelling_silently_from_a_chosen_tree(
    tmp_path, capsys
):
    """Implements: TC-241"""
    root = _bare(tmp_path / "dials")
    cases = (
        ('[authority]\noperator_accepts_through = "DevStg-Arch"\n', "DevStg-Arch"),
        # Spellings older than the vocabulary are not read (D11), so each is the
        # most held, never translated: the retired 0-4 ordinal, the retired key
        # name, and the retired enum where no dial is declared at all.
        ("[authority]\noperator_accepts_through = 1\n", "DevStg-Release"),
        ('[authority]\nhuman_ratification_through = "DevStg-Reqs"\n', "DevStg-Release"),
        ('[authority]\ngate_policy = "autonomous"\n', "DevStg-Release"),
        # a value no reader recognises, and no policy at all: the most held
        ('[authority]\noperator_accepts_through = "devstg-arch"\n', "DevStg-Release"),
        ("", "DevStg-Release"),
    )
    for i, (text, rung) in enumerate(cases):
        _write(root, POLICY, text)
        sha = _commit_all(root, "dial {}".format(i), T_BASE + i)
        assert authority.dial_at(root, sha) == rung, text
        assert authority.dial_at(root, "HEAD") == rung, text
    # The retired one-word FILE is not read either.
    _write(root, POLICY, "[policies]\nreview_rounds = 0\n")
    _write(root, "docs/gate-policy", "# the old enum\nsingle-approve\n")
    _commit_all(root, "the old gate-policy file", T_LATER)
    assert authority.dial_at(root, "HEAD") == "DevStg-Release"
    # An explicitly chosen tree: the index answers for itself.
    _write(root, POLICY, '[authority]\noperator_accepts_through = "DevStg-Boundary"\n')
    _git(root, "add", "--", POLICY)
    assert authority.dial_at(root, None) == "DevStg-Boundary"
    assert authority.dial_at(root, "HEAD") == "DevStg-Release"
    # The live reader of the working tree gives the same rung, and prints nothing.
    assert ac.acceptance_through(root / "docs") == "DevStg-Boundary"
    out = capsys.readouterr()
    assert out.out == "" and out.err == "", out  # silent, every time


# --- TC-243: the kept judgements (WI-1112) ---------------------------------------
# Each loop commit's judgement, its dial and its held lines, is kept in one
# untracked file under the repository's common git directory, keyed by the
# commit, its first parent and the digest of the judging code. Every state the
# file can be in reads as a fresh judgement would: the advisories and the exit
# code never move. "Fresh" below is the check with no file at all to read or
# write (`history_cache_path` answering None, as off git).

hs = ctraj.held_status


def _fresh(root, monkeypatch):
    with monkeypatch.context() as m:
        m.setattr(hs, "history_cache_path", lambda _root: None)
        return ctraj.loop_held_status_findings(root)


def _cache(root):
    return hs.history_cache_path(root)


def _counted(monkeypatch):
    """Count the commits judged afresh, judging them for real."""
    judged = []
    real = hs.loop_commit_judgement

    def judge(root, rev):
        judged.append(rev)
        return real(root, rev)

    monkeypatch.setattr(hs, "loop_commit_judgement", judge)
    return judged


def _key(shas, name, parent):
    return "{}:{}".format(shas[name], shas[parent] if parent else "")


def _plant(root, digests):
    path = _cache(root)
    path.write_text(
        json.dumps({"version": hs.HISTORY_CACHE_VERSION, "digests": digests}),
        encoding="utf-8",
    )
    return path


def _strays(root):
    return [p.name for p in _cache(root).parent.glob("*.tmp")]


def test_the_judgements_are_kept_reused_and_a_new_loop_commit_is_judged_once(
    tmp_path, monkeypatch
):
    root, shas = _history(tmp_path)
    fresh = _fresh(root, monkeypatch)
    judged = _counted(monkeypatch)
    assert not _cache(root).exists()
    # The file lives in the common git directory, untracked.
    common = _git(root, "rev-parse", "--git-common-dir").strip()
    assert _cache(root) == (root / common).resolve() / hs.HISTORY_CACHE_NAME
    assert ctraj.loop_held_status_findings(root) == fresh
    assert sorted(judged) == sorted(shas[n] for n in ("c1", "c2", "l1"))
    assert _cache(root).is_file()
    assert _git(root, "status", "--porcelain") == ""
    # Warm: every kept answer is read, no commit is judged afresh.
    judged.clear()
    assert ctraj.loop_held_status_findings(root) == fresh
    assert judged == []
    # A new loop commit is judged once, and kept.
    _write(root, FRAME, _rows("boundary", B_01="Accepted", B_02="Accepted"))
    new = _commit_all(root, _trailered("loop: accept B-02"), T_LATER)
    after = ctraj.loop_held_status_findings(root)
    assert judged == [new]
    assert after == _fresh(root, monkeypatch)
    assert any(new[:10] in f and "B-02" in f for f in after), after
    judged.clear()
    assert ctraj.loop_held_status_findings(root) == after and judged == []


@pytest.mark.parametrize("state", ["directory", "permission"])
def test_an_unreadable_file_reads_as_a_fresh_judgement(tmp_path, monkeypatch, state):
    root, _shas = _history(tmp_path)
    fresh = _fresh(root, monkeypatch)
    if state == "directory":
        (_cache(root) / "inside").mkdir(parents=True)
    else:
        ctraj.loop_held_status_findings(root)  # a readable, kept file
        real = hs.Path.read_text

        def refuse(self, *a, **kw):
            if self.name == hs.HISTORY_CACHE_NAME:
                raise PermissionError(str(self))
            return real(self, *a, **kw)

        monkeypatch.setattr(hs.Path, "read_text", refuse)
    judged = _counted(monkeypatch)
    assert ctraj.loop_held_status_findings(root) == fresh
    assert len(judged) == 3, judged


CORRUPT = {
    "cut short": '{"version": 1, "digests": {"sha256:x": {"abc": {"dial": "Dev',
    "not json": "\x00\x01 not json",
    "a list": "[]",
    "another version": '{"version": 99, "digests": {}}',
    "digests not a table": '{"version": 1, "digests": []}',
}


@pytest.mark.parametrize("case", sorted(CORRUPT))
def test_a_corrupt_or_partly_written_file_reads_as_fresh_and_is_rewritten(
    tmp_path, monkeypatch, case
):
    root, _shas = _history(tmp_path)
    fresh = _fresh(root, monkeypatch)
    _cache(root).write_text(CORRUPT[case], encoding="utf-8")
    judged = _counted(monkeypatch)
    assert ctraj.loop_held_status_findings(root) == fresh
    assert len(judged) == 3, judged
    data = json.loads(_cache(root).read_text(encoding="utf-8"))
    assert list(data["digests"]) == [hs.judging_digest(root)]
    judged.clear()
    assert ctraj.loop_held_status_findings(root) == fresh and judged == []


@pytest.mark.parametrize(
    "value",
    [123, None, [], {"dial": 7, "held": []}, {"dial": "DevStg-Arch", "held": ["x", 4]}],
)
def test_a_malformed_entry_is_judged_afresh(tmp_path, monkeypatch, value):
    root, shas = _history(tmp_path)
    fresh = _fresh(root, monkeypatch)
    ctraj.loop_held_status_findings(root)
    data = json.loads(_cache(root).read_text(encoding="utf-8"))
    bucket = data["digests"][hs.judging_digest(root)]
    bucket[_key(shas, "c1", "seed")] = value
    _cache(root).write_text(json.dumps(data), encoding="utf-8")
    judged = _counted(monkeypatch)
    assert ctraj.loop_held_status_findings(root) == fresh
    assert judged == [shas["c1"]]


def test_an_entry_under_another_digest_or_first_parent_is_never_read(
    tmp_path, monkeypatch
):
    root, shas = _history(tmp_path)
    fresh = _fresh(root, monkeypatch)
    wrong = {"dial": "DevStg-Boundary", "held": ["external B-09 a -> b (rung x)"]}
    clean = {"dial": "DevStg-Boundary", "held": []}
    digest = hs.judging_digest(root)
    other = {
        _key(shas, n, p): (clean if n in ("c1", "l1") else wrong)
        for n, p in (("c1", "seed"), ("c2", "c1"), ("l1", "c3"))
    }
    _plant(
        root,
        {
            "sha256:" + "0" * 64: other,
            # the right digest, but each commit under a first parent it lacks
            digest: {
                "{}:{}".format(shas[n], "0" * 40): wrong for n in ("c1", "c2", "l1")
            },
        },
    )
    judged = _counted(monkeypatch)
    assert ctraj.loop_held_status_findings(root) == fresh
    assert len(judged) == 3, judged
    # The other digest's bucket is kept beside the new one, never read.
    data = json.loads(_cache(root).read_text(encoding="utf-8"))
    assert "sha256:" + "0" * 64 in data["digests"]
    assert list(data["digests"])[-1] == digest


def test_the_digest_moves_with_every_judging_source_and_the_kit_version(tmp_path):
    here = tmp_path / "scripts"
    for rel in hs.JUDGING_SOURCES:
        dest = here / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes((SCRIPTS / rel).read_bytes())
    root = tmp_path / "repo"
    root.mkdir()
    base = hs.judging_digest(root, here)
    assert base and base == hs.judging_digest(root, SCRIPTS)
    seen = {base}
    for rel in hs.JUDGING_SOURCES:
        path = here / rel
        text = path.read_bytes()
        path.write_bytes(text + b"#")
        seen.add(hs.judging_digest(root, here))
        path.write_bytes(text)
    assert len(seen) == len(hs.JUDGING_SOURCES) + 1
    # A line-ending difference alone does not move it.
    first = here / hs.JUDGING_SOURCES[0]
    text = first.read_bytes()
    first.write_bytes(text.replace(b"\n", b"\r\n"))
    assert hs.judging_digest(root, here) == base
    first.write_bytes(text)
    # The kit version stamp, absent here, moves it when written and changed.
    _write(root, hs.KIT_VERSION_REL, "abc\n")
    stamped = hs.judging_digest(root, here)
    _write(root, hs.KIT_VERSION_REL, "abd\n")
    assert len({base, stamped, hs.judging_digest(root, here)}) == 3
    # A source that cannot be read keeps nothing: no digest.
    first.unlink()
    assert hs.judging_digest(root, here) is None


def _script(name):
    """The kit script a dotted module name names, or None outside the kit."""
    path = SCRIPTS.joinpath(*name.split("."))
    if (path / "__init__.py").is_file():
        return path / "__init__.py"
    path = path.with_suffix(".py")
    return path if path.is_file() else None


def _from_names(node, package):
    """The dotted names one `from ... import ...` statement can load."""
    base = package[: len(package) - node.level + 1] if node.level else []
    module = ".".join(base + ([node.module] if node.module else []))
    prefix = module + "." if module else ""
    return {module} | {prefix + alias.name for alias in node.names}


def _imported(path):
    """Every kit script the module at `path` imports, at any depth of it."""
    package = list(path.relative_to(SCRIPTS).with_suffix("").parts[:-1])
    names = set()
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            names.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            names |= _from_names(node, package)
    prefixes = {
        ".".join(n.split(".")[:i]) for n in names for i in range(1, n.count(".") + 2)
    }
    return {found for found in map(_script, prefixes) if found is not None}


def _closure(start):
    """The kit scripts `start` imports, transitively, as paths relative to
    the scripts directory: every module a judgement can run."""
    seen, todo = set(), {_script(start)}
    while todo:
        path = todo.pop()
        seen.add(path)
        todo |= _imported(path) - seen
    return {p.relative_to(SCRIPTS).as_posix() for p in seen}


def test_the_digest_list_holds_the_judgements_whole_import_closure():
    """The hand list of the digest's sources cannot rot silently: a kit
    module the per-commit judgement can run, entering its import closure
    without entering the list, is named here."""
    assert hs.loop_commit_judgement.__module__ == hs.__name__
    closure = _closure("held_status")
    missing = sorted(closure - set(hs.JUDGING_SOURCES))
    assert not missing, "judging modules not in the digest list: {}".format(missing)
    assert all((SCRIPTS / rel).is_file() for rel in hs.JUDGING_SOURCES)


@pytest.mark.parametrize("state", ["directory", "replace refused"])
def test_a_failed_write_never_fails_the_check_or_moves_its_output(
    tmp_path, monkeypatch, state
):
    root, _shas = _history(tmp_path)
    fresh = _fresh(root, monkeypatch)
    if state == "directory":
        (_cache(root) / "inside").mkdir(parents=True)
    else:

        def refuse(_src, _dst):
            raise PermissionError("read-only")

        monkeypatch.setattr(hs.os, "replace", refuse)
    assert ctraj.loop_held_status_findings(root) == fresh
    assert _strays(root) == []
    assert not _cache(root).is_file()
    if state == "directory":
        proc = run_py([SCRIPTS / "check_trajectory.py", "--root", root], cwd=root)
        assert proc.returncode == 0, proc.stdout + proc.stderr
        assert all(line in proc.stderr for line in fresh), proc.stderr
        assert _strays(root) == []


def test_a_kept_judgement_of_a_commit_history_no_longer_reaches_is_never_reported(
    tmp_path, monkeypatch
):
    root, shas = _history(tmp_path)
    fresh = _fresh(root, monkeypatch)
    _write(root, FRAME, _rows("boundary", B_01="Accepted", B_03="Accepted"))
    gone = _commit_all(root, _trailered("loop: accept B-03"), T_LATER)
    kept = ctraj.loop_held_status_findings(root)
    assert any(gone[:10] in f for f in kept), kept
    _git(root, "reset", "-q", "--hard", "HEAD~1")
    assert (
        hs.judging_digest(root)
        in json.loads(_cache(root).read_text(encoding="utf-8"))["digests"]
    )
    assert ctraj.loop_held_status_findings(root) == fresh


def _blob_object(root, rev, rel):
    oid = _git(root, "rev-parse", "{}:{}".format(rev, rel)).strip()
    return root / ".git" / "objects" / oid[:2] / oid[2:]


def test_a_judgement_that_met_a_failed_read_is_reported_and_never_kept(
    tmp_path, monkeypatch
):
    root, shas = _history(tmp_path)
    fresh = _fresh(root, monkeypatch)
    # c1's frame (shared by the lane commit, which writes the same bytes)
    # becomes unreadable: its tree lists it, its blob is gone.
    blob = _blob_object(root, shas["c1"], FRAME)
    os.chmod(blob, stat.S_IWRITE | stat.S_IREAD)
    hidden = blob.with_name(blob.name + ".hidden")
    blob.rename(hidden)
    broken = _fresh(root, monkeypatch)
    assert broken != fresh  # the read failed, as today
    assert ctraj.loop_held_status_findings(root) == broken
    data = json.loads(_cache(root).read_text(encoding="utf-8"))
    bucket = data["digests"][hs.judging_digest(root)]
    assert _key(shas, "c1", "seed") not in bucket
    assert _key(shas, "l1", "c3") not in bucket
    assert _key(shas, "c2", "c1") in bucket  # a clean judgement is kept
    # The object store repaired, the next run judges those two afresh.
    hidden.rename(blob)
    judged = _counted(monkeypatch)
    assert ctraj.loop_held_status_findings(root) == fresh
    assert sorted(judged) == sorted([shas["c1"], shas["l1"]])


def test_a_root_commit_and_an_absent_registry_side_are_no_failed_read(
    tmp_path, monkeypatch
):
    # A root commit has no parent to read, and a commit that adds a registry
    # has no before side: both are answers, so the judgement is kept.
    root = _bare(tmp_path / "rooted")
    _write(root, FRAME, _rows("boundary", B_01="Accepted"))
    first = _commit_all(root, _trailered("loop: the first frame"), T_BASE)
    _write(root, POLICY, _dial("DevStg-Boundary"))
    _write(root, INTERFACES, _rows("interface", IF_001="Accepted"))
    second = _commit_all(root, _trailered("loop: the interfaces"), T_BASE + 1)
    findings = ctraj.loop_held_status_findings(root)
    assert findings == _fresh(root, monkeypatch) and len(findings) == 1, findings
    bucket = json.loads(_cache(root).read_text(encoding="utf-8"))["digests"]
    assert set(bucket[hs.judging_digest(root)]) == {
        first + ":",
        "{}:{}".format(second, first),
    }


def _replaced_repo(tmp_path):
    """A seed and one loop commit moving B-01 Drafted -> Accepted on a rung its
    dial holds, run once so its judgement is kept."""
    root = _bare(tmp_path / "replaced")
    _write(root, POLICY, _dial("DevStg-Boundary"))
    _write(root, FRAME, _rows("boundary", B_01="Drafted"))
    seed = _commit_all(root, "seed: the frame", T_BASE)
    _write(root, FRAME, _rows("boundary", B_01="Accepted"))
    loop = _commit_all(root, _trailered("loop: accept B-01"), T_BASE + 1)
    kept = ctraj.loop_held_status_findings(root)
    assert len(kept) == 1 and loop[:10] in kept[0], kept
    return root, seed, loop, kept


def _replace_parent_tree(root, seed, loop):
    """Replace the first parent's tree by the loop commit's own, so a fresh
    judgement of the loop commit sees no move at all."""
    _git(root, "replace", _rev(root, seed + "^{tree}"), _rev(root, loop + "^{tree}"))


@pytest.mark.parametrize("base", ["default", "configured"])
def test_while_replacements_could_apply_no_kept_judgement_is_read_or_written(
    tmp_path, monkeypatch, base
):
    """Review round 1 (Sol): an object replacement changes what a judgement
    reads without changing its key, so while one could apply the run judges
    every loop commit afresh and keeps nothing."""
    root, seed, loop, kept = _replaced_repo(tmp_path)
    if base == "configured":
        monkeypatch.setenv("GIT_REPLACE_REF_BASE", "refs/elsewhere/")
    _replace_parent_tree(root, seed, loop)
    if base == "configured":
        assert _git(root, "for-each-ref", "refs/elsewhere/").strip()
    fresh = _fresh(root, monkeypatch)
    assert fresh == [] and fresh != kept  # the replacement moved the answer
    before = _cache(root).read_bytes()
    judged = _counted(monkeypatch)
    assert ctraj.loop_held_status_findings(root) == fresh
    assert judged == [loop]
    assert _cache(root).read_bytes() == before  # nothing written either


def test_a_grafts_file_turns_the_kept_judgements_off(tmp_path, monkeypatch):
    root, seed, loop, kept = _replaced_repo(tmp_path)
    grafts = _cache(root).parent / "info" / "grafts"
    grafts.parent.mkdir(exist_ok=True)
    grafts.write_text(seed + "\n", encoding="utf-8")
    fresh = _fresh(root, monkeypatch)
    assert fresh == kept
    before = _cache(root).read_bytes()
    judged = _counted(monkeypatch)
    assert ctraj.loop_held_status_findings(root) == fresh
    assert judged == [loop]
    assert _cache(root).read_bytes() == before


def test_with_replacements_disabled_for_the_run_the_kept_judgements_stay_on(
    tmp_path, monkeypatch
):
    root, seed, loop, kept = _replaced_repo(tmp_path)
    _replace_parent_tree(root, seed, loop)
    monkeypatch.setenv("GIT_NO_REPLACE_OBJECTS", "1")
    fresh = _fresh(root, monkeypatch)
    assert fresh == kept  # git reads the objects as committed
    judged = _counted(monkeypatch)
    assert ctraj.loop_held_status_findings(root) == fresh
    assert judged == []


def test_linked_worktrees_share_one_file(tmp_path, monkeypatch):
    root, shas = _history(tmp_path)
    fresh = _fresh(root, monkeypatch)
    ctraj.loop_held_status_findings(root)
    linked = tmp_path / "linked"
    _git(root, "worktree", "add", "-q", "-b", "side", str(linked))
    pin_autocrlf(linked)
    assert _cache(linked) == _cache(root)
    judged = _counted(monkeypatch)
    assert ctraj.loop_held_status_findings(linked) == fresh
    assert judged == []
    _write(linked, FRAME, _rows("boundary", B_01="Accepted", B_04="Accepted"))
    own = _commit_all(linked, _trailered("loop: accept B-04"), T_LATER)
    found = ctraj.loop_held_status_findings(linked)
    assert judged == [own] and any(own[:10] in f for f in found), found
    judged.clear()
    assert ctraj.loop_held_status_findings(linked) == found and judged == []


def test_a_write_landing_between_another_writers_read_and_replace_loses_nothing_true(
    tmp_path, monkeypatch
):
    """Two writers, interleaved deterministically: writer B's whole write lands
    between writer A's read of the file and A's replace. A's replace wins,
    the file parses, no temporary file is left, and B's commit, its answer
    lost, is judged afresh on its next run: a lost race costs a judgement,
    never a wrong answer."""
    root, shas = _history(tmp_path)
    fresh = _fresh(root, monkeypatch)
    linked = tmp_path / "linked"
    _git(root, "worktree", "add", "-q", "-b", "side", str(linked))
    pin_autocrlf(linked)
    _write(linked, FRAME, _rows("boundary", B_01="Accepted", B_04="Accepted"))
    own = _commit_all(linked, _trailered("loop: accept B-04"), T_LATER)
    side_fresh = _fresh(linked, monkeypatch)
    real = os.replace
    order = []

    def interleaved(src, dst):
        if not order:
            order.append("B writes")
            assert ctraj.loop_held_status_findings(linked) == side_fresh
        order.append("replace")
        return real(src, dst)

    monkeypatch.setattr(hs.os, "replace", interleaved)
    assert ctraj.loop_held_status_findings(root) == fresh
    monkeypatch.setattr(hs.os, "replace", real)
    assert order == ["B writes", "replace", "replace"]
    data = json.loads(_cache(root).read_text(encoding="utf-8"))
    assert _strays(root) == []
    bucket = data["digests"][hs.judging_digest(root)]
    assert _key(shas, "c1", "seed") in bucket
    judged = _counted(monkeypatch)
    assert ctraj.loop_held_status_findings(linked) == side_fresh
    assert not [k for k in bucket if k.startswith(own)] and judged == [own]
    # A replace the platform refuses once (a reader holding the file) is retried.
    attempts = []

    def busy_once(src, dst):
        attempts.append(dst)
        if len(attempts) == 1:
            raise PermissionError("in use")
        return real(src, dst)

    _cache(root).unlink()
    monkeypatch.setattr(hs.os, "replace", busy_once)
    assert ctraj.loop_held_status_findings(root) == fresh
    assert len(attempts) == 2 and _cache(root).is_file() and _strays(root) == []


def test_cold_and_warm_runs_print_byte_identical_output(tmp_path):
    root, _shas = _history(tmp_path)
    runs = []
    for extra in ([], ["--strict"]):
        for _temperature in ("cold", "warm"):
            if _temperature == "cold" and _cache(root).exists():
                _cache(root).unlink()
            proc = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS / "check_trajectory.py"),
                    "--root",
                    str(root),
                    *extra,
                ],
                cwd=root,
                capture_output=True,
            )
            runs.append((tuple(extra), proc.returncode, proc.stdout, proc.stderr))
        assert _cache(root).is_file()
    for i in (0, 2):
        assert runs[i][1:] == runs[i + 1][1:], (runs[i], runs[i + 1])
    assert b"loop commit" in runs[0][3]
