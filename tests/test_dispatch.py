"""dispatch.py — the dispatcher loop (WI-374; renamed from drive.py at WI-381).

The dispatch loop is COMPOSITION: schedule.py's frontier picks, integrate.py
claims and merges, agent_loop.py's worker role builds (launched by lane.py).
What this module pins is the loop's own contract — the joints, not the parts
(each part's own suite already pins it):

  * an unwired agent command refuses BEFORE anything is claimed;
  * an empty frontier drains the queue and exits 0 — success, not an error;
  * a refusing claim rung stops the run loudly (never skipped);
  * the tracked pause stops the CLAIM and nothing else (§5.6): one appearing
    MID-RUN stops the next claim, a fresh launch under one still resumes the
    lane in flight and merges it, and exit 8 comes when nothing is left in
    flight;
  * a FINISHED branch that still owes a review round is RESUMED as a worker
    before the merge slot ever sees it (2026-09-04, WI-590);
  * a worker that reports DONE without finishing its branch trips the drive
    loop's own stall guard (the trunk-unmoved counter);
  * a worker that could not finish HANDS BACK (WI-387, §A3) — NEEDS-OPERATOR no
    longer stops the run, the WI returns to trunk blocked, and the loop drives
    on to the drained banner; a failing handback is reverted to a checks-inert
    artefact and merges anyway; a CRASHED worker is not a handback and keeps
    the parked-resume path;
  * end-to-end on a REAL scaffold: claim -> injected worker close -> the REAL
    §A2 landing checks -> merge -> drained banner; and the same flow with a
    breaking change stops on the FAILING checks with the branch still parked;
  * the SPECULATIVE half of the station protocol (WI-386): `_drain` refreshes
    every finished branch BEFORE it takes the merge slot, so the 11-minute checks
    never holds the exclusive turn to advance trunk. That one call is the whole
    speculation — deleting it restricts the design to pessimistic, which the
    integrator's own suite covers from the other side.

The worker seam is injected in every test (`run(root, args, worker=...)`) —
the real subprocess launch of agent_loop.py --wi is agent_loop's own tested
surface — but integrate.py and the checks are REAL: a stubbed checks here would be
exactly the vacuous pass the integrator exists to make impossible. Git
fixtures are real repositories for the same reason as tests/test_integrate.py
(the queue derives everything from history), and the helper shapes are copied
from that module per this suite's no-cross-test-import idiom.

Implements: TC-137, TC-144, TC-148
"""

import argparse
import os
import subprocess
import sys

from conftest import (
    MARKER_DECLARATION,
    hooks_on,
    SCRIPTS,
    declare_trunk,
    disable_blackout,
    env_gate_skipif,
    load_script,
    make_minimal_project,
    pin_autocrlf,
    record_ids,
    run_py,
    set_process_key,
    skip_without_env_gates,
)

pytestmark = env_gate_skipif("git")

drv = load_script("dispatch")
# Imported after `load_script` has put scripts/ on sys.path.
from kitlib import provenance  # noqa: E402
from integrate_fixtures import claim_by_hand  # noqa: E402

# The trailer's label has ONE home; a literal here would be a second one
# that could drift silently past every test in this file.
integ = drv.integrate

T_BASE = 1_000_000
T_CODE = 1_000_100
T_LATER = 1_000_200


def _git(root, *args, env=None):
    proc = subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        env=env,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    return proc.stdout


def _commit(root, message, when=None):
    """Commit everything. Under the loop marker `dispatch.run` sets, this is a
    worker SESSION's commit, so it ends with the `Loop-Session` trailer the
    session prompt tells it to write (SR-209) - the merge slot refuses a loop
    lane holding a commit without one. Outside a run it is the fixture's own
    setup, a person's commit, and is left exactly as given."""
    env = dict(os.environ)
    if when is not None:
        stamp = "@{} +0000".format(when)
        env["GIT_AUTHOR_DATE"] = stamp
        env["GIT_COMMITTER_DATE"] = stamp
    _git(root, "add", "-A", env=env)
    _git(root, "commit", "-qm", provenance.with_loop_trailer(message), env=env)


def git_repo(root, branch="main"):
    skip_without_env_gates("git")
    _git(root, "init", "-q")
    hooks_on(root)  # every route refuses a checkout without hooks
    pin_autocrlf(root)  # WI-461/WI-465; see conftest.pin_autocrlf
    _git(root, "config", "user.email", "t@example.com")
    _git(root, "config", "user.name", "T")
    _git(root, "config", "commit.gpgsign", "false")
    _git(root, "symbolic-ref", "HEAD", "refs/heads/" + branch)
    (root / "seed.txt").write_text("seed\n", encoding="utf-8", newline="\n")
    # out/ holds integrate.py's lock file, which persists between drains; an
    # unignored one reads as dirt at the NEXT cycle's clean-trunk check (the
    # same stock-scaffold finding tests/test_integrate.py records).
    (root / ".gitignore").write_text("out/\n", encoding="utf-8", newline="\n")
    write_watermark(root, WI=401)
    declare_trunk(root, branch)
    _commit(root, "seed", when=T_BASE)
    return root


def write_watermark(root, **marks):
    """Give a bare fixture repo the `docs/id-watermark` every real repo carries.

    `trace.read_watermark` RAISES on an absent file rather than reading it as
    "no id is taken" — and the intake mint reads the mark to pick the next id,
    so a repo without one cannot mint at all. Seeded here (before any claim) so
    the file is repo furniture rather than something a later trunk commit
    introduces."""
    body = "".join(
        "{} = {}\n".format(space, marks.get(space, 0))
        for space in "ASSET CMP DP IF LLR MOD OI PART PB REPO SN SR TC WI".split()
    )
    path = root / "docs" / "id-watermark"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8", newline="\n")
    return path


def spec_text(
    wid,
    safety="ordinary",
    specref=None,
    deliverable="A widget, shipped.",
    checks_stage=None,
    needs=(),
):
    lines = [
        'id = "{}"'.format(wid),
        'title = "Widget"',
        'workstream = "ws"',
        'sr_refs = ["SR-001"]',
        "needs = [{}]".format(", ".join('"{}"'.format(n) for n in needs)),
        'safety_class = "{}"'.format(safety),
        "order = 0",
    ]
    if checks_stage:
        lines.append('checks_stage = "{}"'.format(checks_stage))
    if specref:
        lines.append('specref = "{}"'.format(specref))
    text = "+++\n" + "".join(ln + "\n" for ln in lines) + "+++\n"
    if deliverable:
        text += "\n## Deliverable\n\n" + deliverable + "\n"
    return text


def write_spec(root, where, wid, slug="widget", **kw):
    path = root / "docs" / "work" / where / "{}-{}.md".format(wid, slug)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(spec_text(wid, **kw), encoding="utf-8", newline="\n")
    return path


def drive_args(**kw):
    """The argparse surface drive.run reads, with per-test overrides."""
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


def parked_repo(tmp_path, wid="WI-401", branch="wi-401"):
    """An interrupted run's state: the trunk holds active/<branch>/<spec> and
    the branch exists with that same tree (unfinished — the spec never moved
    to complete/), which is exactly what _parked_branches must resume."""
    root = git_repo(tmp_path)
    write_spec(root, "active/" + branch, wid, specref="seed.txt")
    _commit(root, "claim: {} -> active/{}".format(wid, branch), when=T_CODE)
    _git(root, "branch", branch)
    return root


class Recorder:
    """A worker stand-in that records calls and plays scripted exit codes."""

    def __init__(self, outcomes=(0,), effect=None):
        self.calls = []
        self.outcomes = list(outcomes)
        self.effect = effect

    def __call__(self, root, branch, wi_id, args):
        self.calls.append((branch, wi_id))
        if self.effect is not None:
            self.effect(root, branch, wi_id)
        return self.outcomes.pop(0) if self.outcomes else 0


# --- preflight and the empty frontier -----------------------------------------


def test_drive_refuses_an_unwired_agent_command_before_claiming(
    tmp_path, capfd, monkeypatch
):
    # The claim is a trunk commit; a run that would claim first and then
    # discover no worker can launch leaves a parked branch behind for nothing.
    monkeypatch.delenv("AGENT_CMD", raising=False)
    root = git_repo(tmp_path)
    write_spec(root, "queued", "WI-401", specref="seed.txt")
    _commit(root, "file WI-401", when=T_CODE)

    rc = drv.run(root, drive_args(agent_cmd=None), worker=None)
    assert rc == 2
    assert "no agent command wired" in capfd.readouterr().err
    assert (root / "docs" / "work" / "queued" / "WI-401-widget.md").is_file()
    assert "wi-401-widget" not in _git(root, "branch", "--format=%(refname:short)")


def test_drive_unwired_config_still_drains_an_empty_queue_to_zero(
    tmp_path, capfd, monkeypatch
):
    # The config preflight is applied only when work needs a worker: an inert
    # scaffold (empty AGENT_CMD, no enable-list) with an EMPTY queue is a
    # successful drain, not a config error — the spec's empty-frontier
    # contract wins (codex cross-review, round 1).
    monkeypatch.delenv("AGENT_CMD", raising=False)
    root = git_repo(tmp_path)

    rc = drv.run(root, drive_args(agent_cmd=None), worker=None)
    assert rc == 0
    assert "queue drained" in capfd.readouterr().out


def test_a_claim_dir_with_no_branch_ref_no_longer_stops_the_run(tmp_path, capfd):
    # WI-387 DELETED `_stranded_claims`. It existed only because the claim
    # advanced trunk BEFORE cutting the branch, so a crash between the two
    # writes left a claim no lane could reach; the claim now writes the branch
    # first and that window is gone (tests/test_integrate.py drives the
    # abandoned-claim shape it leaves instead). What remains here — a
    # hand-made active/ directory with no branch — is residue, not a
    # half-claim, and residue must not stop a run that has nothing to do.
    root = git_repo(tmp_path)
    write_spec(root, "active/wi-401", "WI-401", specref="seed.txt")
    _commit(root, "residue: a hand-made claim directory", when=T_CODE)
    worker = Recorder()

    rc = drv.run(root, drive_args(), worker=worker)
    assert rc == 0
    assert "queue drained" in capfd.readouterr().out
    assert worker.calls == []


def test_drive_refuses_a_dirty_trunk_before_resuming(tmp_path, capfd):
    # The claim rung's clean-trunk refusal, hoisted to the cycle top: the
    # parked-resume path must meet it too, BEFORE a worker session runs.
    root = parked_repo(tmp_path)
    (root / "scratch.txt").write_text("uncommitted\n", encoding="utf-8")
    worker = Recorder()

    rc = drv.run(root, drive_args(), worker=worker)
    assert rc == 2
    assert "working tree is dirty" in capfd.readouterr().err
    assert worker.calls == []


def test_a_dirty_operator_scratchpad_does_not_stop_the_drive(tmp_path, capfd):
    # WI-612: the operator-only paths are the operator's, edited continuously and
    # never a lane's deliverable. Resume and done detection already read past
    # them; the tick-top clean-trunk refusal now does too, so the parked lane
    # resumes (and stalls on this do-nothing worker) instead of the run
    # stopping at the preflight over the operator's notes.
    root = parked_repo(tmp_path)
    pad = root / drv.ac.OPERATOR_ONLY_PATHS[0]
    pad.write_text("operator notes\n", encoding="utf-8", newline="\n")
    _commit(root, "the operator's scratchpad", when=T_LATER)
    pad.write_text("operator notes, mid-edit\n", encoding="utf-8", newline="\n")
    worker = Recorder(outcomes=(0, 0))

    rc = drv.run(root, drive_args(stall_limit=2), worker=worker)
    err = capfd.readouterr().err
    assert "working tree is dirty" not in err
    assert rc == 4 and "STALL" in err
    assert worker.calls == [("wi-401", "WI-401"), ("wi-401", "WI-401")]
    assert pad.read_text(encoding="utf-8") == "operator notes, mid-edit\n"


def test_drive_empty_frontier_drains_and_exits_zero(tmp_path, capfd):
    # A finished queue is SUCCESS: the drained banner at exit 0 (the done-when
    # names this outcome explicitly — an empty frontier is not an error).
    root = git_repo(tmp_path)
    worker = Recorder()

    rc = drv.run(root, drive_args(), worker=worker)
    assert rc == 0
    out = capfd.readouterr().out
    assert "queue drained" in out and "0 WI(s) integrated" in out
    assert worker.calls == []


def test_a_plain_launch_runs_serial_unless_the_lanes_dial_admits_more(tmp_path):
    root = git_repo(tmp_path)
    assert drv._lane_count(drive_args(), root) == 1  # no dial declared: serial
    assert drv._lane_count(drive_args(lanes=2), root) == 2


# --- the composed refusals stop the run ---------------------------------------


def test_drive_claim_refusal_stops_the_run(tmp_path, capfd):
    # The SpecRef rung (WI-370) fires inside integrate.claim; the driver must
    # surface it and STOP — never skip to the next WI, never talk past it.
    root = git_repo(tmp_path)
    write_spec(root, "queued", "WI-401", specref=None)
    _commit(root, "file WI-401", when=T_CODE)
    worker = Recorder()

    rc = drv.run(root, drive_args(), worker=worker)
    assert rc == 1
    assert "carries no SpecRef" in capfd.readouterr().err
    assert worker.calls == []
    assert (root / "docs" / "work" / "queued" / "WI-401-widget.md").is_file()


def test_a_spec_name_that_is_no_valid_branch_stops_the_run_before_a_claim(
    tmp_path, capfd
):
    root = git_repo(tmp_path)
    write_spec(root, "queued", "WI-401", slug="bad..name", specref="seed.txt")
    _commit(root, "file WI-401", when=T_CODE)
    worker = Recorder()

    rc = drv.run(root, drive_args(), worker=worker)
    assert rc == drv.ac.EXIT_PREFLIGHT
    assert "does not map to a valid git branch name" in capfd.readouterr().err
    assert worker.calls == []


def write_pause(root, reason="owner says stop", since="2026-07-31"):
    """The tracked §5.6 pause, uncommitted — the caller commits it with
    whatever else its scenario is writing."""
    path = root / "docs" / "work" / "pause"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        'reason = "{}"\nsince = "{}"\n'.format(reason, since),
        encoding="utf-8",
        newline="\n",
    )
    return path


def test_drive_pause_appearing_mid_run_stops_the_next_claim(tmp_path, capfd):
    """Implements: TC-131"""
    # §5.6: pause = stop CLAIMING, and ONLY that. The file is re-read at the
    # top of every tick, so one dropped while a worker ran stops the next
    # CLAIM — while the lane in flight finishes, refreshes and MERGES, which is
    # what "drain to a clean, merged stop" means. Exit 8 with the pause banner,
    # not a claim-rung refusal, and the queued row still queued.
    root = stub_harness_repo(tmp_path)
    write_spec(root, "queued", "WI-402", slug="second", specref="seed.txt")
    _commit(root, "file WI-402 behind WI-401", when=T_CODE)
    closing = closing_all_worker()

    def worker(r, branch, wi_id, args):
        code = closing(r, branch, wi_id, args)
        write_pause(r)
        _commit(r, "pause: owner says stop", when=T_LATER)
        return code

    rc = drv.run(root, drive_args(), worker=worker, tier="smoke")
    assert rc == 8
    err = capfd.readouterr().err
    assert "PAUSED" in err and "owner says stop" in err
    # The lane in flight finished and MERGED; the next frontier row did not
    # move at all.
    assert closing.calls == [("wi-401-widget", "WI-401")], closing.calls
    assert (root / "docs" / "work" / "complete" / "WI-401-widget.md").is_file()
    assert (root / "docs" / "work" / "queued" / "WI-402-second.md").is_file()


def test_a_fresh_launch_under_a_pause_resumes_the_lane_in_flight(tmp_path, capfd):
    """Implements: TC-131"""
    # MEASURED 2026-09-04: a fresh `agent_loop.py --root .` under a tracked
    # pause exited 8 AT ONCE, with an active claim whose lane was parked
    # mid-work — the pause stranding the very in-flight lane its own contract
    # (§5.6, and the pause file's own header) promises to finish and merge.
    # The claim is the only act a pause stops.
    root = stub_harness_repo(tmp_path)  # WI-401 queued, and a declared checks
    write_spec(root, "active/wi-402", "WI-402", slug="parked", specref="seed.txt")
    write_pause(root)
    _commit(root, "claim WI-402 + pause: owner says stop", when=T_LATER)
    _git(root, "branch", "wi-402")
    worker = closing_all_worker()

    rc = drv.run(root, drive_args(), worker=worker, tier="smoke")

    assert rc == 8
    assert worker.calls == [("wi-402", "WI-402")], worker.calls
    # It finished AND unloaded — the pause never strands finished work.
    assert (root / "docs" / "work" / "complete" / "WI-402-parked.md").is_file()
    # ...and still claimed nothing new.
    assert (root / "docs" / "work" / "queued" / "WI-401-widget.md").is_file()
    err = capfd.readouterr().err
    assert "PAUSED" in err and "nothing left in flight" in err


def test_a_pause_with_nothing_in_flight_exits_paused_at_once(tmp_path, capfd):
    """Implements: TC-028"""
    # The other half of the same rule, unchanged: with no lane live, none
    # parked and nothing finished-but-unmerged, there is nothing to drain and
    # the run stops on the pause banner without claiming the ready row.
    root = git_repo(tmp_path)
    write_spec(root, "queued", "WI-401", specref="seed.txt")
    write_pause(root)
    _commit(root, "file WI-401 + pause: owner says stop", when=T_CODE)
    worker = Recorder()

    rc = drv.run(root, drive_args(), worker=worker)

    assert rc == 8
    assert worker.calls == []
    err = capfd.readouterr().err
    assert "PAUSED" in err and "owner says stop" in err
    assert (root / "docs" / "work" / "queued" / "WI-401-widget.md").is_file()


def test_drive_resumes_a_parked_branch_and_stalls_on_no_progress(tmp_path, capfd):
    # A parked claim from an interrupted run is picked up FIRST (resume, not
    # refuse) — and a worker that keeps reporting DONE without finishing its
    # branch cannot loop forever: the trunk never moves, so the drive loop's
    # own stall guard aborts (exit 4).
    root = parked_repo(tmp_path)
    worker = Recorder(outcomes=(0, 0))

    rc = drv.run(root, drive_args(stall_limit=2), worker=worker)
    assert rc == 4
    assert "STALL" in capfd.readouterr().err
    assert worker.calls == [("wi-401", "WI-401"), ("wi-401", "WI-401")]


def test_a_dispatcher_poll_ticks_its_keep_warm_with_lanes_out(
    tmp_path, capfd, monkeypatch
):
    """The dispatcher builds its keep-warm once per run and ticks it on its
    polls, telling it whether lanes are out, and says each line it returns.

    Implements: TC-268
    """

    class Warmer:
        def __init__(self):
            self.ticks = []

        def tick(self, work_pending):
            self.ticks.append(work_pending)
            return ["keep-warm: a test line"]

    warmer, built = Warmer(), []
    monkeypatch.setattr(
        drv.session_service,
        "keep_warmer",
        lambda root, cfg: built.append(cfg) or warmer,
    )
    root = parked_repo(tmp_path)
    rc = drv.run(root, drive_args(stall_limit=2), worker=Recorder(outcomes=(0, 0)))
    assert rc == 4
    assert len(built) == 1 and len(warmer.ticks) >= 2 and True in warmer.ticks
    captured = capfd.readouterr()
    assert "keep-warm: a test line" in captured.out + captured.err


def test_a_crashed_worker_stays_parked_and_the_next_cycle_resumes_it(tmp_path, capfd):
    # §A3 draws the line at DECIDED vs CRASHED. A crash (an exit code the
    # worker's own vocabulary does not contain) is deliberately NOT a hang: the
    # branch exists and the specs are still in active/<branch>/, so the
    # parked-resume path handles it exactly as before and a worker that keeps
    # dying is bounded by the stall guard rather than by a run-stop.
    root = parked_repo(tmp_path)
    worker = Recorder(outcomes=(1, 1))

    rc = drv.run(root, drive_args(stall_limit=2), worker=worker)
    assert rc == 4
    err = capfd.readouterr().err
    assert "CRASHED (exit 1)" in err and "STALL" in err
    assert len(worker.calls) == 2
    assert (root / "docs" / "work" / "active" / "wi-401" / "WI-401-widget.md").is_file()
    assert "wi-401" in _git(root, "branch", "--format=%(refname:short)")


def test_a_parked_lane_claimed_with_two_specs_stops_the_run(tmp_path, capfd):
    # A lane carries exactly one work item. A parked branch whose trunk claim
    # holds TWO specs (the historical joined record, made by hand) is outside
    # that contract, so the resume stops the run loudly, naming the branch,
    # before any lane mechanics run: no worker launch, no commit, no move.
    root = git_repo(tmp_path)
    specs = [
        write_spec(root, "queued", "WI-401", slug="alpha", specref="seed.txt"),
        write_spec(root, "queued", "WI-402", slug="beta", specref="seed.txt"),
    ]
    claim_by_hand(root, "wi-401", specs, when=T_CODE)
    head = _git(root, "rev-parse", "HEAD").strip()
    tip = _git(root, "rev-parse", "wi-401").strip()
    worker = Recorder(outcomes=(0, 0))

    rc = drv.run(root, drive_args(stall_limit=2), worker=worker)
    captured = capfd.readouterr()
    assert worker.calls == []
    assert rc == drv.ac.EXIT_PREFLIGHT
    assert "wi-401" in captured.out + captured.err
    assert _git(root, "rev-parse", "HEAD").strip() == head
    assert _git(root, "rev-parse", "wi-401").strip() == tip
    active = root / "docs" / "work" / "active" / "wi-401"
    assert (active / "WI-401-alpha.md").is_file()
    assert (active / "WI-402-beta.md").is_file()


# --- one lane's mechanics (LLR-150): worktree, worker, refresh ------------------


def test_a_lane_finds_its_worktree_through_the_integrators_one_home(
    tmp_path, monkeypatch
):
    asked = []

    def home(root, branch):
        asked.append((root, branch))
        return tmp_path / "the-one-home", None

    monkeypatch.setattr(drv.lane.integrate, "lane_worktree", home)
    assert drv.lane.ensure_worktree(tmp_path, "wi-401") == (
        tmp_path / "the-one-home",
        None,
    )
    assert asked == [(tmp_path, "wi-401")]


def test_the_worker_argv_names_the_lanes_one_item_and_forwards_the_dials(tmp_path):
    args = drive_args(
        session_timeout=60,
        session_idle_timeout=30,
        no_session_echo=True,
        live_status=True,
        model="m",
        model_map="BUILD=m",
        cmd_map="c",
        prompt_map="REVIEW-A=r.md",
        tier_map="BUILD=strong",
        prefer_map="BUILD=x",
        wait_on_limit=5,
    )
    argv = drv.lane.worker_argv(tmp_path, tmp_path / "wt", "wi-401", "WI-401", args)
    assert argv[0] == str(drv.ac.harness_python(tmp_path))
    pairs = dict(zip(argv, argv[1:]))
    assert pairs["--worktree"] == str(tmp_path / "wt")
    assert pairs["--wi"] == "WI-401" and pairs["--train"] == "wi-401"
    assert argv.count("--wi") == 1
    for flag, value in (
        ("--agent-cmd", "stub-agent"),
        ("--session-timeout", "60"),
        ("--session-idle-timeout", "30"),
        ("--model", "m"),
        ("--model-map", "BUILD=m"),
        ("--cmd-map", "c"),
        ("--prompt-map", "REVIEW-A=r.md"),
        ("--tier-map", "BUILD=strong"),
        ("--prefer-map", "BUILD=x"),
        ("--stall-limit", "3"),
        ("--wait-on-limit", "5"),
        ("--limit-retry-fallback", "3600"),
    ):
        assert pairs.get(flag) == value, flag
    assert "--no-session-echo" in argv and "--live-status" in argv


class _Proc:
    def __init__(self, code=0):
        self.code = code

    def poll(self):
        return None

    def wait(self):
        return self.code


def test_the_dispatchers_launch_spawns_and_the_blocking_form_is_a_declared_seam(
    tmp_path, monkeypatch, capsys
):
    spawned = []

    def spawn(root, branch, wi_id, args):
        spawned.append((root, branch, wi_id, args))
        return _Proc(5), None

    monkeypatch.setattr(drv.ac, "git", lambda root, *args: (0, "HEAD-SHA"))
    monkeypatch.setattr(drv.lane, "spawn_worker", spawn)
    table = []
    drv._launch(tmp_path, table, "wi-1", "WI-1", False, "ARGS", None)
    assert spawned == [(tmp_path, "wi-1", "WI-1", "ARGS")]
    assert isinstance(table[0].proc, _Proc), "the default launch does not wait"
    # The blocking form waits on the same spawn and returns its exit code.
    assert drv.lane.run_worker(tmp_path, "wi-1", "WI-1", "ARGS") == 5
    monkeypatch.setattr(drv.lane, "spawn_worker", lambda *a: (None, "no worktree"))
    assert drv.lane.run_worker(tmp_path, "wi-1", "WI-1", "ARGS") == (
        drv.ac.EXIT_PREFLIGHT
    )
    assert "no worktree" in capsys.readouterr().err
    # A declared seam: nothing in the kit calls it, and the injected worker the
    # launch substitutes takes its shape.
    import inspect

    callers = [
        path.name
        for path in SCRIPTS.rglob("*.py")
        if "run_worker(" in path.read_text(encoding="utf-8") and path.name != "lane.py"
    ]
    assert callers == []
    shape = list(inspect.signature(drv.lane.run_worker).parameters)
    assert shape == list(inspect.signature(spawn).parameters)


def test_the_station_refresh_is_the_lanes_own_subprocess(tmp_path, monkeypatch):
    import types

    popened = []
    monkeypatch.setattr(
        drv.lane,
        "subprocess",
        types.SimpleNamespace(
            DEVNULL=subprocess.DEVNULL,
            Popen=lambda argv, **kwargs: popened.append((argv, kwargs)) or "PROC",
        ),
    )
    monkeypatch.setattr(drv.lane.ac, "harness_python", lambda root: "HARNESS-PY")
    assert drv.lane.spawn_refresh(tmp_path, "wi-401", "smoke") == "PROC"
    ((argv, kwargs),) = popened
    assert argv[0] == "HARNESS-PY"
    assert argv[1] == str(SCRIPTS / "integrate.py")
    assert argv[2:] == [
        "--root",
        str(tmp_path),
        "refresh",
        "--branch",
        "wi-401",
        "--tier",
        "smoke",
    ]
    assert kwargs == {"cwd": str(tmp_path), "stdin": subprocess.DEVNULL}


def test_the_lane_mechanics_write_no_state_file_and_open_no_back_channel():
    import ast

    tree = ast.parse((SCRIPTS / "lane.py").read_text(encoding="utf-8"))
    called = {
        node.func.attr if isinstance(node.func, ast.Attribute) else node.func.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, (ast.Attribute, ast.Name))
    }
    assert not called & {
        "open",
        "write_text",
        "write_bytes",
        "read_text",
        "mkdir",
        "socket",
        "Pipe",
        "Queue",
    }


# --- a parked lane at a filed operator-held step (LLR-143) -----------------------
#
# A claimed row whose `needs` cites a pending open item reads `blocked` in the
# shared schedule (LLR-288), and the worker brief composes no assignment for
# it. The resume must agree: the blocked lane keeps its claim and draws no
# worker, while the ready row beside it is claimed and driven.


def parked_beside_ready_repo(tmp_path, oi_status):
    """WI-401 queued and ready (the stub harness), beside WI-402 parked on
    `wi-402` with `needs` citing OI-005, whose registry row reads
    `oi_status`."""
    root = stub_harness_repo(tmp_path)
    req = root / "docs" / "requirements"
    req.mkdir(parents=True, exist_ok=True)
    (req / "open-items.toml").write_text(
        '[open_item.OI-005]\ntitle = "The operator\'s call"\nstatus = "{}"\n'.format(
            oi_status
        ),
        encoding="utf-8",
        newline="\n",
    )
    write_spec(
        root,
        "active/wi-402",
        "WI-402",
        slug="parked",
        specref="seed.txt",
        needs=("OI-005",),
    )
    _commit(root, "claim: WI-402 -> active/wi-402, citing OI-005", when=T_LATER)
    _git(root, "branch", "wi-402")
    return root


def test_a_parked_blocked_lane_draws_no_worker_and_the_ready_row_is_claimed(
    tmp_path, capfd
):
    root = parked_beside_ready_repo(tmp_path, "pending")
    disp = {
        r["id"]: r["disposition"]
        for r in drv.schedule.evaluate(
            drv.schedule._load(root), oi_status=drv.schedule.load_oi_status(root)
        )
    }
    assert disp == {"WI-401": "ready", "WI-402": "blocked"}, disp
    worker = closing_all_worker()

    rc = drv.run(root, drive_args(), worker=worker, tier="smoke")

    captured = capfd.readouterr()
    # No worker launch for the blocked lane; the ready row is claimed and driven.
    assert worker.calls == [("wi-401-widget", "WI-401")], worker.calls
    assert "resuming parked branch wi-402" not in captured.out, captured.out
    # The blocked lane keeps its claim: spec still in active/, branch still there.
    active = root / "docs" / "work" / "active" / "wi-402" / "WI-402-parked.md"
    assert active.is_file()
    assert "wi-402" in _git(root, "branch", "--format=%(refname:short)").split()
    assert not list((root / "docs" / "handbacks").glob("WI-402-*.md"))
    # The ready row merged, and the run ended without a stall.
    assert (root / "docs" / "work" / "complete" / "WI-401-widget.md").is_file()
    assert "STALL" not in captured.err, captured.err
    assert rc == 0, captured.out + captured.err


def test_a_parked_lane_citing_a_ruled_item_still_resumes_first(tmp_path, capfd):
    # Already-correct behaviour, pinned beside the blocked case: a parked lane
    # whose claimed row reads anything but `blocked` keeps today's resume
    # admission, first and ahead of the ready row. Adequacy witness: an
    # implementation that excluded every parked lane, or every lane whose
    # `needs` cites an open item (rather than reading the row's `blocked`
    # disposition), would claim WI-401 first and never resume WI-402 here.
    root = parked_beside_ready_repo(tmp_path, "ruled")
    worker = closing_all_worker()

    rc = drv.run(root, drive_args(), worker=worker, tier="smoke")

    captured = capfd.readouterr()
    assert "resuming parked branch wi-402 (WI-402)" in captured.out, captured.out
    assert worker.calls == [
        ("wi-402", "WI-402"),
        ("wi-401-widget", "WI-401"),
    ], worker.calls
    complete = root / "docs" / "work" / "complete"
    assert (complete / "WI-402-parked.md").is_file()
    assert (complete / "WI-401-widget.md").is_file()
    assert rc == 0, captured.out + captured.err


# --- the third terminal outcome: HANDBACK (WI-387, §A3) -----------------------
#
# These run the WHOLE cycle — claim, worker, close, refresh, merge, next cycle —
# against a stub harness rather than a bootstrapped scaffold, because what is
# under test is the loop's decision and the shape it lands in trunk, not the
# checks. The stub check is CONDITIONAL (failing exactly while the lane's own broken
# file is present), which is what lets the ruling on a failing handback be driven end to
# end instead of asserted about: an always-failing stub could not show the second
# refresh passing. Helper shapes are copied from tests/test_integrate.py per
# this suite's no-cross-test-import idiom.

STUB_TRUNK_STEP = "pass\n"

STUB_CHECK = """import pathlib
import sys

if pathlib.Path("broken.py").exists():
    print("  FAIL  tests+coverage   exit 1 (0.2s)")
    sys.exit(1)
print("  PASS  tests+coverage   0.2s")
"""


def stub_harness_repo(tmp_path):
    """A trunk with WI-401 queued, a DECLARED checks, and a stub harness in the
    tree — the smallest repo a full drive cycle can actually run in."""
    root = git_repo(tmp_path)
    (root / ".gitignore").write_text("out/\n", encoding="utf-8", newline="\n")
    (root / "docs" / "stack.ini").parent.mkdir(parents=True, exist_ok=True)
    # [generated] declared the way the shipped template does it: the WI-388
    # intake mint commits its regeneration in the same bookkeeping commit
    # (RULING-6), so a repo that has not declared its generated artifacts
    # would flag its own intake — same reason test_integrate.declare_generated
    # gives for the claim.
    (root / "docs" / "stack.ini").write_text(
        "[product]\ntest = {py} -m pytest -q\n"
        + MARKER_DECLARATION
        + "[generated]\nPROJECT_STATE.html = trajectory\n",
        encoding="utf-8",
        newline="\n",
    )
    (root / "docs" / "review-policy").write_text("0\n", encoding="utf-8", newline="\n")
    scripts = root / "scripts"
    scripts.mkdir(exist_ok=True)
    (scripts / "trunk_step.py").write_text(
        STUB_TRUNK_STEP, encoding="utf-8", newline="\n"
    )
    (scripts / "check.py").write_text(STUB_CHECK, encoding="utf-8", newline="\n")
    write_spec(root, "queued", "WI-401", specref="seed.txt")
    _commit(root, "seed: the stub harness, the declared checks and WI-401", when=T_CODE)
    return root


def building_worker(exit_code, files=()):
    """A worker that writes `files` into its lane worktree and then reports
    `exit_code` WITHOUT closing its specs — the shape of a session that got
    part-way and then could not proceed."""

    def worker(root, branch, wi_id, args):
        wt, err = drv.integrate.lane_worktree(root, branch)
        assert err is None, err
        for name, text in files:
            (wt / name).write_text(text, encoding="utf-8", newline="\n")
        return exit_code

    return worker


def _returned(root, wid="WI-401"):
    path = root / "docs" / "work" / "queued" / "{}-widget.md".format(wid)
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def then_closing(first_worker):
    """`first_worker` for call 1, the closing shape for every later call.

    A handback's merge now MINTS the disposition row at intake (WI-388, R3),
    and the same run drives it — so a stub worker that fails every call would
    stop the run at the R3 no-recursion refusal (the invariant working, but
    not these tests' subject). The second session records its judgement by
    drafting a successor and closing the disposition row, the way a real
    adjudication session ends — OI-73 REFUSES a partial/cancelled disposition
    that queues no successor, so the stub drafts one to stay conformant."""
    calls = []
    successor = """
## Dispositions

```toml
title = "Continue the {wi} work by another route"
workstream = "process"
buildtier = "quick"
```

Re-land the reviewed parts.
"""

    def worker(root, branch, wi_id, args):
        calls.append((branch, wi_id))
        if len(calls) == 1:
            return first_worker(root, branch, wi_id, args)
        wt, err = drv.integrate.lane_worktree(root, branch)
        assert err is None, err
        for spec in sorted((wt / "docs" / "work" / "active" / branch).glob("WI-*.md")):
            text = spec.read_text(encoding="utf-8")
            # A `disposition`-brief adjudication row must queue a successor
            # (OI-73). Draft one unless the row already carries a Dispositions
            # section (a fresh mint never does).
            if 'brief = "disposition"' in text and "\n## Dispositions\n" not in text:
                text += successor.format(wi=wi_id)
            dst = wt / "docs" / "work" / "complete" / spec.name
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(text, encoding="utf-8", newline="\n")
            _git(wt, "rm", "-q", "docs/work/active/{}/{}".format(branch, spec.name))
        _commit(wt, "{}: adjudicated + closed".format(wi_id), when=T_LATER)
        return 0

    worker.calls = calls
    return worker


def test_a_needs_operator_worker_hands_back_and_the_run_keeps_going(tmp_path, capfd):
    # THE RUN-STOP THIS DELETES. Exit 7 used to end the whole walk-away run
    # with the branch parked. Now the lane closes into trunk and the driver
    # carries on to the drained banner — asserted at exit 0, not just by the
    # absence of a 7, because "kept working" is the property that matters.
    root = stub_harness_repo(tmp_path)
    worker = then_closing(building_worker(7, [("half-done.py", "VALUE = 1\n")]))

    rc = drv.run(root, drive_args(), worker=worker, tier="smoke")
    assert rc == 0
    out = capfd.readouterr().out
    assert "handback: closed WI-401 as partial from wi-401-widget" in out, out
    assert "merged (WI-401=partial)" in out, out
    assert "queue drained" in out, out

    # The WI is back in trunk, blocked, with its note — and the branch is gone.
    spec = _returned(root)
    # SR-144: the spec's DEFINITION is untouched — the close's record is a
    # separate immutable report, and the folder (terminal `partial/`) is
    # what keeps the row off the frontier, so no blockref is written.
    assert "## Handback" not in spec
    assert "blockref" not in spec
    report = (root / "docs" / "handbacks" / "WI-401-wi-401-widget.md").read_text(
        encoding="utf-8"
    )
    assert 'claimed_outcome = "partial"' in report
    assert "worker exit 7 (NEEDS-JUDGEMENT)" in report
    # The dispatcher cannot judge the keep/discard split and SAYS so,
    # rather than leaving the report silent about it.
    assert 'split_decided_by = "adjudicator"' in report
    assert "wi-401-widget" not in _git(root, "branch", "--format=%(refname:short)")
    # The partial work landed in trunk, which is the whole point of handing
    # back rather than parking: a future WI can pick it up from here.
    assert (root / "half-done.py").read_text(encoding="utf-8") == "VALUE = 1\n"
    # ...and the handback's merge MINTED the disposition row at intake
    # (WI-388, ruling R3), which this same run then drove to a close.
    assert worker.calls[1][1] == "WI-402", worker.calls
    assert list((root / "docs" / "work" / "complete").glob("WI-402-*.md"))


def test_a_decided_exit_after_the_lane_closed_merges_on_its_declared_outcome(
    tmp_path, capfd
):
    # THE OTHER DIAGONAL of the invariant's boundary. A review escalation lands
    # at the END of a lane, so the close may already be written when the worker
    # reports a decided failure — and `hand_back` reads the claimed spec out of
    # `active/<branch>/` in the LANE, where a closed lane no longer has one. It
    # failed with an OSError and stopped the run over a branch that would have
    # merged cleanly (REVIEW-A round 1, driven). The tree has already named an
    # outcome; the drain merges it on that.
    root = stub_harness_repo(tmp_path)

    def worker(root_, branch, wi_id, args):
        wt, err = drv.integrate.lane_worktree(root_, branch)
        assert err is None, err
        (wt / "shipped.py").write_text("VALUE = 1\n", encoding="utf-8", newline="\n")
        src = wt / "docs" / "work" / "active" / branch / "WI-401-widget.md"
        dst = wt / "docs" / "work" / "complete" / "WI-401-widget.md"
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(
            src.read_text(encoding="utf-8").replace('specref = "seed.txt"\n', ""),
            encoding="utf-8",
            newline="\n",
        )
        _git(wt, "rm", "-q", "docs/work/active/{}/WI-401-widget.md".format(branch))
        _commit(wt, "WI-401: build + close", when=T_LATER)
        return 6  # EXIT_BUDGET, after the close was already written

    rc = drv.run(root, drive_args(), worker=worker, tier="smoke")
    assert rc == 0
    out = capfd.readouterr().out
    assert "already out of active/" in out, out
    assert "merged (WI-401=merged)" in out, out
    assert (root / "docs" / "work" / "complete" / "WI-401-widget.md").is_file()
    assert (root / "shipped.py").is_file()


def _build_and_close_in_the_lane(root, branch):
    wt, err = drv.integrate.lane_worktree(root, branch)
    assert err is None, err
    (wt / "shipped.py").write_text("VALUE = 1\n", encoding="utf-8", newline="\n")
    src = wt / "docs" / "work" / "active" / branch / "WI-401-widget.md"
    dst = wt / "docs" / "work" / "complete" / "WI-401-widget.md"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(
        src.read_text(encoding="utf-8").replace('specref = "seed.txt"\n', ""),
        encoding="utf-8",
        newline="\n",
    )
    _git(wt, "rm", "-q", "docs/work/active/{}/WI-401-widget.md".format(branch))
    _commit(wt, "WI-401: build + close", when=T_LATER)


def test_a_run_that_claims_builds_and_merges_never_pushes(tmp_path, capfd):
    root = stub_harness_repo(tmp_path)
    remote = tmp_path.parent / (tmp_path.name + "-remote.git")  # off the trunk
    _git(tmp_path.parent, "init", "-q", "--bare", str(remote))
    _git(root, "remote", "add", "origin", str(remote))

    def worker(root_, branch, wi_id, args):
        _build_and_close_in_the_lane(root_, branch)
        return 0

    rc = drv.run(root, drive_args(), worker=worker, tier="smoke")
    assert rc == 0
    assert "merged (WI-401=merged)" in capfd.readouterr().out
    assert _git(remote, "for-each-ref") == ""  # nothing reached the remote


def test_a_failing_handback_is_reverted_to_a_checks_inert_artefact_and_merges(
    tmp_path, capfd
):
    # THE RULED CASE (operator decision 1). The lane hands back code the checks
    # refuses, which would be the one branch that could still hang. Instead the
    # code is reverted, the failing diff lands as a `.patch`, the second
    # refresh passes and the branch merges — so trunk ends with the record
    # and without the failure.
    root = stub_harness_repo(tmp_path)
    worker = then_closing(building_worker(7, [("broken.py", "VALUE = (\n")]))

    rc = drv.run(root, drive_args(), worker=worker, tier="smoke")
    assert rc == 0
    captured = capfd.readouterr()
    assert "quarantining it" in captured.err, captured.err
    assert "handback: quarantined wi-401-widget" in captured.out, captured.out
    assert "merged (WI-401=partial)" in captured.out, captured.out

    assert not (root / "broken.py").exists()  # nothing live to fail anything
    patch = root / "docs" / "work" / "handback" / "wi-401-widget.patch"
    assert patch.is_file()
    assert "VALUE = (" in patch.read_text(encoding="utf-8")
    # The close report survives the quarantine: it is BOOKKEEPING, and
    # reverting it would destroy the event identity the disposition mint
    # keys off — a terminal row nothing is owed a judgement for.
    assert (root / "docs" / "handbacks" / "WI-401-wi-401-widget.md").is_file()


def failure_capped_worker(reds):
    """A worker whose build kept failing at its commit checks for `reds` rounds:
    each round commits a failing build and then the loop's own record of it, a
    session log keyed by that build's sha with the checks' summary. It then ends
    with the failure cap's exit code, specs still in active/."""

    def worker(root, branch, wi_id, args):
        wt, err = drv.integrate.lane_worktree(root, branch)
        assert err is None, err
        logs = wt / "docs" / "iteration"
        logs.mkdir(parents=True, exist_ok=True)
        for n in range(1, reds + 1):
            (wt / "broken.py").write_text(
                "VALUE = (\n# round {}\n".format(n), encoding="utf-8", newline="\n"
            )
            _commit(wt, "build round {}".format(n), when=T_LATER + 2 * n)
            sha = _git(wt, "rev-parse", "HEAD").strip()
            (logs / "t1-{:03d}-20261021-00000{}.log".format(n, n)).write_text(
                "# agent session log\n# session: {:03d}\n# train: t1\n"
                "# phase: BUILD\n# outcome: COMMITTED\n# checks-failed: {}\n"
                "# checks-summary: CHECKS-FAIL-MARKER {}\n".format(n, sha, n),
                encoding="utf-8",
                newline="\n",
            )
            _commit(wt, "telemetry: round {}".format(n), when=T_LATER + 2 * n + 1)
        return drv.ac.EXIT_CHECK_FAILURE_CAP

    return worker


def test_a_failure_cap_exit_closes_the_lane_partial_with_typed_fields_and_the_drain_quarantines_it(
    tmp_path, capfd
):
    """Implements: TC-381"""
    # TC-381. The failure cap is a decided worker outcome: the dispatcher closes
    # the lane partial with typed fields, its reason naming the count and the
    # last checks summary, and the drain's failing refresh quarantines the lane.
    root = stub_harness_repo(tmp_path)
    worker = then_closing(failure_capped_worker(3))

    rc = drv.run(root, drive_args(), worker=worker, tier="smoke")
    captured = capfd.readouterr()
    report = root / "docs" / "handbacks" / "WI-401-wi-401-widget.md"
    assert report.is_file(), captured.out + captured.err
    text = report.read_text(encoding="utf-8")
    assert 'claimed_outcome = "partial"' in text
    reason = (
        "commit-check failure cap: 3 consecutive failed rounds ([build] "
        "stop_lane_after_consecutive_commit_check_failures = 3); "
        "last run: CHECKS-FAIL-MARKER 3"
    )
    assert 'reason = "{}"'.format(reason) in text, text
    assert (
        "The lane's commit checks kept failing, so its build is not delivered: "
        "last run: CHECKS-FAIL-MARKER 3"
    ) in text, text
    assert 'split_decided_by = "adjudicator"' in text
    # Not the acceptance-level escalation a NEEDS-OPERATOR exit gets: a dispatcher
    # that closed the cap as a judgement call would tier it strong and label
    # it NEEDS-JUDGEMENT.
    assert 'suggested_tier = "medium"' in text, text
    assert "NEEDS-JUDGEMENT" not in text, text
    assert "handback: quarantined wi-401-widget" in captured.out, captured.out
    assert (root / "docs" / "work" / "handback" / "wi-401-widget.patch").is_file()
    assert not (root / "broken.py").exists()
    assert rc == 0


# --- end to end against the REAL checks ------------------------------------------

E2E_GOOD_SRC = '''"""Demo module. Implements: SR-001"""


def add(a, b):
    """Add two numbers. Implements: SR-001, LLR-001"""
    return a + b
'''

E2E_BAD_SRC = '''"""Demo module. Implements: SR-001"""


def add(a, b):
    """Add two numbers. Implements: SR-001, LLR-001"""
    return a - b
'''


def scaffold_with_queued_wi(tmp_path, checks_stage=None):
    """A bootstrapped, DevStg-Impl-complete scaffold with WI-401 queued — the state a
    plain launch starts from. Mirrors test_integrate.scaffolded_closed_branch
    (fixture notes there), except the WI is still QUEUED: claiming it is the
    driver's job under test."""
    skip_without_env_gates("git")
    repo = tmp_path / "repo"
    repo.mkdir()
    proc = run_py([SCRIPTS / "bootstrap.py", "--dest", repo], cwd=tmp_path)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    make_minimal_project(repo)
    # SN-028: one policy home — the scaffold ships docs/process.toml.
    set_process_key(repo, "policies", "review_rounds", 0)
    # WI-428: bootstrap.py copies the template's LIVE blackout window, and this
    # module launches the coordinator for real. Left alone, a weekday run
    # between 12:00 and 19:00 UTC would sleep instead of testing.
    disable_blackout(repo)
    with (repo / ".gitignore").open("a", encoding="utf-8", newline="\n") as fh:
        fh.write("out/\n")
    write_spec(
        repo, "queued", "WI-401", specref="docs/log.md", checks_stage=checks_stage
    )
    record_ids(repo)  # WI-401 is an ALLOCATED id; the mark must cover it
    _git(repo, "init", "-q")
    hooks_on(repo)  # every route refuses a checkout without hooks
    pin_autocrlf(repo)  # WI-461/WI-465; see conftest.pin_autocrlf
    _git(repo, "config", "user.email", "t@example.com")
    _git(repo, "config", "user.name", "T")
    _git(repo, "config", "commit.gpgsign", "false")
    _commit(repo, "seed: the scaffolded project", when=T_BASE)
    return repo


def closing_worker(src_text):
    """The injected worker: does what a real worker session's committed
    evidence amounts to — one product commit + the closing move to complete/
    (SpecRef cleared per R-F) on the claimed branch, via its own worktree."""

    def worker(root, branch, wi_id, args):
        wt = root.parent / ("wt-" + branch)
        _git(root, "worktree", "add", str(wt), branch)
        (wt / "src" / "demo.py").write_text(src_text, encoding="utf-8", newline="\n")
        spec = wt / "docs" / "work" / "active" / branch / "WI-401-widget.md"
        dst = wt / "docs" / "work" / "complete" / "WI-401-widget.md"
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(
            spec.read_text(encoding="utf-8").replace('specref = "docs/log.md"\n', ""),
            encoding="utf-8",
            newline="\n",
        )
        _git(wt, "rm", "-q", "docs/work/active/{}/WI-401-widget.md".format(branch))
        _commit(wt, "WI-401: build + close", when=T_CODE)
        return 0

    return worker


def test_drive_end_to_end_claims_builds_merges_and_drains(tmp_path, capfd):
    repo = scaffold_with_queued_wi(tmp_path)

    rc = drv.run(repo, drive_args(), worker=closing_worker(E2E_GOOD_SRC), tier="smoke")
    assert rc == 0
    out = capfd.readouterr().out

    # The claim happened, the merge landed, the branch unloaded, the worker
    # worktree GC'd, and the drained banner counted the one integration.
    assert (repo / "docs" / "work" / "complete" / "WI-401-widget.md").is_file()
    # git tracks files, not directories: the emptied active/<branch>/ dir may
    # linger on disk — what must be gone is any claimed SPEC.
    assert not list((repo / "docs" / "work" / "active").rglob("WI-*.md"))
    branches = _git(repo, "branch", "--format=%(refname:short)")
    assert "wi-401-widget" not in branches
    assert not (repo.parent / "wt-wi-401-widget").exists()

    # THE SPECULATIVE HALF (WI-386): the driver refreshed the finished branch
    # BEFORE taking the slot, so the slot found it already merge-ready and never
    # had to fall back to refreshing in-slot. If `_drain`'s refresh call were
    # dropped, everything above would still pass and only this would fail —
    # which is the point of asserting it separately from "it merged".
    assert "integrate: refreshed wi-401-widget onto trunk" in out, out
    assert "is not merge-ready" not in out, out
    # ...and the merged tip is the refresh commit, carrying the checks' own
    # record for exactly that tree.
    merged_tip = _git(repo, "rev-list", "--parents", "-n", "1", "HEAD").split()[2]
    assert integ.refresh_passed_checks(repo, "wi-401-widget", merged_tip) is not None


def test_drive_stops_on_failing_landing_checks(tmp_path, capfd):
    # The worker's "close" breaks the product test: the REAL checks fail at the
    # §A2 refresh — on the branch, where the lane that caused it can fix it —
    # and the driver STOPS with the branch still claimed. Nothing merged,
    # nothing skipped, and (unlike the landing checks this replaced) nothing
    # parked on a candidate branch for someone to go and read.
    #
    # THE WI PINS ITS OWN `checks_stage` SINCE THE OI-30 D2 CEILING, and that is not
    # test-plumbing — it is this test proving the escape hatch the ruling rests
    # on. `sr_bar` now stops at DevStg-Tests, so a fully accepted scaffold no
    # longer DERIVES DevStg-Impl, and the `tests+coverage` step is tagged for
    # DevStg-Impl alone: without the pin the broken product source below would
    # sail through passing checks. The `checks_stage` frontmatter key (WI-388) is exactly
    # the "`--gate DevStg-Impl` stays explicitly invocable" half of the
    # ruling, and it is what a lane that wants the strict plan uses.
    #
    # MEASURED CONSEQUENCE, NAMED FOR THE SITTING (log 2026-08-15m): under the
    # ceiling, a derived-gate plan never reaches DevStg-Impl, so
    # `tests+coverage` and `module-coverage` stop being selected by derivation
    # for every repo — they are in `check.ADVISORY_EXCLUDE`, so the open-window
    # advisory tier does not cover them either.
    repo = scaffold_with_queued_wi(tmp_path, checks_stage="DevStg-Impl")

    rc = drv.run(repo, drive_args(), worker=closing_worker(E2E_BAD_SRC), tier="smoke")
    assert rc == 1
    err = capfd.readouterr().err
    assert "checks FAIL on the refreshed tree" in err
    assert "wi-401-widget" in _git(repo, "branch", "--format=%(refname:short)")
    assert not (repo / "docs" / "work" / "complete" / "WI-401-widget.md").exists()
    # The lane is left exactly where the worker left it: no refresh commit, no
    # record, so the slot could not merge it even if something tried.
    assert integ.refresh_passed_checks(repo, "wi-401-widget") is None


# --- the spine barrier, end to end (WI-381, §A4/§A8) ---------------------------


def closing_all_worker(recorder=None):
    """A worker that closes the claimed spec on its branch (specref cleared
    per R-F) — the any-branch sibling of `closing_worker`, driving the
    admitted assignment exactly as one agent_loop --wi session would."""
    calls = recorder if recorder is not None else []

    def worker(root, branch, wi_id, args):
        calls.append((branch, wi_id))
        wt, err = drv.integrate.lane_worktree(root, branch)
        assert err is None, err
        for spec in sorted((wt / "docs" / "work" / "active" / branch).glob("WI-*.md")):
            dst = wt / "docs" / "work" / "complete" / spec.name
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(
                spec.read_text(encoding="utf-8").replace('specref = "seed.txt"\n', ""),
                encoding="utf-8",
                newline="\n",
            )
            _git(
                wt,
                "rm",
                "-q",
                "docs/work/active/{}/{}".format(branch, spec.name),
            )
        _commit(wt, "{}: build + close".format(wi_id), when=T_LATER)
        return 0

    worker.calls = calls
    return worker


def test_spine_rows_admit_one_per_exclusive_turn(tmp_path, capfd):
    # §A4, one work item per lane: spine rows sort first (rank 0) and each
    # admits ALONE on its own branch, one per exclusive turn - the worker seam
    # receives one id per launch - and the ordinary row behind the barrier
    # waits until the last spine lane is back before it is admitted.
    root = stub_harness_repo(tmp_path)
    write_spec(
        root, "queued", "WI-501", slug="alpha", safety="spine", specref="seed.txt"
    )
    write_spec(
        root, "queued", "WI-502", slug="beta", safety="spine", specref="seed.txt"
    )
    _commit(root, "file two spine rows", when=T_LATER)
    worker = closing_all_worker()

    rc = drv.run(root, drive_args(), worker=worker, tier="smoke")
    out = capfd.readouterr().out
    assert worker.calls == [
        ("wi-501-alpha", "WI-501"),
        ("wi-502-beta", "WI-502"),
        ("wi-401-widget", "WI-401"),
    ], out
    assert rc == 0
    assert "claiming WI-501 on wi-501-alpha (exclusive)" in out, out
    assert "claiming WI-502 on wi-502-beta (exclusive)" in out, out
    claims = [line for line in out.splitlines() if "claiming" in line]
    assert claims and not any(";" in line for line in claims), claims
    complete = root / "docs" / "work" / "complete"
    for name in ("WI-501-alpha.md", "WI-502-beta.md", "WI-401-widget.md"):
        assert (complete / name).is_file(), name
    assert "queue drained" in out


def hand_finished_branch(
    root, rows=(("WI-777", "residue"),), branch="wi-777", trailers=False, claimed=False
):
    """A lane finished BETWEEN runs, by hand: trunk still shows its spec(s)
    under active/, while the branch has already moved them to complete/. That
    is what `finished_branches` calls residue at the next tick — finished,
    unmerged, and settled by whichever drain reaches it first.

    `rows` is a list because a hand-made historical lane may carry SEVERAL WIs
    (the multi-item claims made before one work item per lane), and a residue
    count that credits branches instead of WIs is only visible when a residue
    branch carries more than one. Trunk must already hold everything it is
    going to hold when this is called: the branch is cut from HEAD, and §A2
    admits it only while trunk is still its ancestor.

    `claimed` records the claim of its one row as `integrate.claim` does
    (queued -> active under the one-id claim subject), the commit a full-lane
    review binds to (WI-884); otherwise the claim is the by-hand move a manual
    lane makes."""
    ids = [w for w, _s in rows]
    for wid, slug in rows:
        home = "queued" if claimed else "active/" + branch
        spec = write_spec(root, home, wid, slug=slug, specref="seed.txt")
        if claimed:
            _commit(root, "queue {}".format(wid), when=T_CODE)
            active = root / "docs" / "work" / "active" / branch / spec.name
            active.parent.mkdir(parents=True, exist_ok=True)
            spec.rename(active)
    subject = "claim: {} -> active/{} (by hand)".format(";".join(ids), branch)
    if claimed:
        (wid,) = ids  # the claim writer composes one work item's subject
        subject = drv.ac.claim_subject(wid, branch)
    _commit(root, subject, when=T_CODE)
    _git(root, "branch", branch)
    wt, err = drv.integrate.lane_worktree(root, branch)
    assert err is None, err
    for wid, slug in rows:
        name = "{}-{}.md".format(wid, slug)
        src = wt / "docs" / "work" / "active" / branch / name
        dst = wt / "docs" / "work" / "complete" / name
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(
            src.read_text(encoding="utf-8").replace('specref = "seed.txt"\n', ""),
            encoding="utf-8",
            newline="\n",
        )
        _git(wt, "rm", "-q", "docs/work/active/{}/{}".format(branch, name))
    message = "hand-finished between runs"
    if trailers:
        # What a REAL close commits: the `WI:` completion trailer that is the
        # worker's one result channel (`agent_common.train_evidence`), and the
        # evidence the resumed preflight tells a lane's own closed row from a
        # stale assignment by. Off by default so the branches that only need
        # to be residue stay exactly what they were.
        message += "\n\n" + "".join("WI: {}\n".format(wid) for wid, _s in rows)
    _commit(wt, message, when=T_LATER)
    return branch


def test_residue_settled_at_barrier_open_is_counted_in_the_drained_banner(
    tmp_path, capfd
):
    # REVIEW-A finding 3, the reviewer's two-branch drive. The spine row opens
    # the barrier, and the barrier-open `_drain` settles the hand-finished
    # lane so the spine row runs as the sole toucher of trunk. That merge is real
    # — the spec lands in complete/ — but the arm did not credit it, so the
    # run's own banner disowned a WI it had just integrated. `_station_exit`
    # has counted its residue this way since REVIEW-A round 1; this is the
    # same contract, on the other admission path.
    root = stub_harness_repo(tmp_path)
    # TWO spine rows, each admitted alone on its own exclusive turn, so the
    # barrier opens twice and the residue is settled (and counted) at the
    # first opening only.
    write_spec(
        root, "queued", "WI-501", slug="alpha", safety="spine", specref="seed.txt"
    )
    write_spec(
        root, "queued", "WI-502", slug="beta", safety="spine", specref="seed.txt"
    )
    _commit(root, "file two spine rows", when=T_LATER)
    # ...and the residue branch carries TWO, a hand-made historical shape: the
    # barrier-open credit is taken from the residue branches' claimed specs,
    # so a single-WI residue branch cannot tell WIs from branches.
    hand_finished_branch(root, rows=(("WI-777", "residue"), ("WI-778", "second")))
    worker = closing_all_worker()

    rc = drv.run(root, drive_args(), worker=worker, tier="smoke")
    assert rc == 0
    out = capfd.readouterr().out
    complete = root / "docs" / "work" / "complete"
    # All of them really did integrate: the residue at barrier-open, the two
    # spine rows it made way for, and the ordinary row behind the barrier.
    for name in (
        "WI-777-residue.md",
        "WI-778-second.md",
        "WI-501-alpha.md",
        "WI-502-beta.md",
        "WI-401-widget.md",
    ):
        assert (complete / name).is_file(), name
    assert "5 WI(s) integrated this run." in out, out
    # Every way this count has been wrong, pinned by name so no regression can
    # pass by printing a merely plausible number: 3 dropped the residue
    # entirely (the original finding), and 4 is either unit counted as
    # branches — the residue branch's second WI.
    for wrong in ("2 WI(s)", "3 WI(s)", "4 WI(s)"):
        assert wrong + " integrated this run." not in out, (wrong, out)


# --- a FINISHED lane that still owes a review round (2026-09-04, WI-590) ------


def _declare_review_policy(root, value):
    """Declare the reviewer dial in the LEGACY home the stub fixture uses —
    `stub_harness_repo` writes `docs/review-policy`, and seeding
    `docs/process.toml` beside it would trip the SN-028 two-homes refusal
    (`agent_common.config_conflicts`) rather than change the policy."""
    (root / "docs" / "review-policy").write_text(
        "{}\n".format(value), encoding="utf-8", newline="\n"
    )


def test_a_finished_branch_that_owes_a_round_is_resumed_not_integrated(tmp_path, capfd):
    # MEASURED 2026-09-04 ON WI-590. The lane was DONE — every spec out of
    # active/, mechanically closed — and then its TREE moved (a rework of the
    # spec's `## Dispositions`). The next launch handed the finished branch
    # straight to the merge slot, which refused "no logged review round names
    # its current tree", and the run exited: no worker ever resumed to draw the
    # owed round, so a supervisor had to draw it by hand. The coordinator must
    # ASK first — a finished branch that owes a round is resumed as a worker
    # (the parked-resume path), and only one that owes nothing takes the slot.
    root = stub_harness_repo(tmp_path)
    _declare_review_policy(root, 1)
    _commit(root, "declare review-policy 1", when=T_CODE)
    # Finished, claimed, and no round names its tree.
    hand_finished_branch(root, claimed=True)

    worker = Recorder(outcomes=(0,))
    rc = drv.run(root, drive_args(stall_limit=2), worker=worker, tier="smoke")

    # RESUMED — on the finished branch, by the parked-resume path's own banner.
    assert worker.calls == [("wi-777", "WI-777")], worker.calls
    out = capfd.readouterr().out
    assert "resuming parked branch wi-777" in out, out
    # ...and NOT integrated on the strength of a round nobody drew: this stub
    # worker draws none either, so the slot still refuses and the run stops —
    # the point is that a worker got the chance first.
    assert rc != 0
    assert not (root / "docs" / "work" / "complete" / "WI-777-residue.md").is_file()
    # The claim behind it never happened: an unfinished lane comes home first.
    assert (root / "docs" / "work" / "queued" / "WI-401-widget.md").is_file()


def test_a_finished_branch_that_owes_nothing_goes_straight_to_the_slot(tmp_path, capfd):
    # The other side of the same question, and the behaviour that must NOT
    # change: with the reviewer dial off, nothing is owed at any tree, so the
    # residue branch is the integrator's — never a worker session spent
    # re-opening a lane the slot would have taken.
    root = stub_harness_repo(tmp_path)  # docs/review-policy = 0
    hand_finished_branch(root)
    worker = closing_all_worker()

    rc = drv.run(root, drive_args(), worker=worker, tier="smoke")

    assert rc == 0
    assert (root / "docs" / "work" / "complete" / "WI-777-residue.md").is_file()
    assert all(branch != "wi-777" for branch, _ids in worker.calls), worker.calls


def test_the_worker_preflight_passes_the_resumed_finished_lane(tmp_path):
    # The far end of the resume: `agent_loop --wi WI-777` on a lane whose rows
    # the LANE ITSELF already closed. The preflight's terminal-status rung
    # refuses a STALE assignment, and the 2026-09-04 fix tells the two apart by
    # the branch's own `WI:` trailer in merge-base(trunk, HEAD)..HEAD — driven
    # here on the shape the coordinator now hands it, so the resume cannot be
    # arranged upstream and refused downstream.
    root = git_repo(tmp_path)
    hand_finished_branch(root, trailers=True)
    wt, err = drv.integrate.lane_worktree(root, "wi-777")
    assert err is None, err

    args = argparse.Namespace(wi="WI-777", train=None, interactive=False)
    failures = drv.ac.preflight(wt, "stub-agent", args)

    assert not [f for f in failures if "stale assignment" in f], failures
    assert (
        drv.ac.stale_terminal_assignment(
            wt, "WI-777", drv.ac.load_wi_registry(wt)["WI-777"]
        )
        is False
    )


def test_attended_acceptance_row_drains_and_exits_zero_with_the_banner(tmp_path, capfd):
    """Implements: TC-143"""
    # THE HONEST CORRECTION (§A8): before WI-381 a queued gate row sorted
    # first, the driver claimed ready[0], `_claim_refusal` rejected it and the
    # run stopped NONZERO — a failure banner over a machine that had finished
    # everything it was allowed to do. Under `attended` the dispatcher must
    # not dispatch an acceptance: drain, leave the cards on open-items.html,
    # exit 0 with the honest banner — and take no ordinary work past the
    # pending acceptance either (the §A8 premise: no work can be taken).
    root = git_repo(tmp_path)
    write_spec(
        root, "queued", "WI-600", slug="accept", safety="gate", specref="seed.txt"
    )
    write_spec(root, "queued", "WI-401", specref="seed.txt")
    _commit(root, "file the acceptance row", when=T_CODE)
    worker = Recorder()

    rc = drv.run(root, drive_args(), worker=worker)
    assert rc == 0
    out = capfd.readouterr().out
    # WI-412 (REVIEW-A finding 1): this fixture is the reviewer's driven
    # corner — a queued gate row with ZERO pending cards. The banner must name
    # the queued row, NOT send the operator to a page that renders "None - no
    # durable operator action is pending".
    assert "1 queued acceptance row(s)" in out, out
    assert "no card has projected to open-items.html yet" in out, out
    assert "acceptance(s) waiting in open-items.html" not in out, out
    assert worker.calls == []
    assert (root / "docs" / "work" / "queued" / "WI-600-accept.md").is_file()


def test_surface_banner_names_both_sources_and_never_sums_them(tmp_path, monkeypatch):
    """Implements: TC-143"""
    # The mixed arm. `_pending_cards` and `surfaced` OVERLAP — one waiting row
    # can be both a projected card and a queued gate row — so they must never
    # be SUMMED. Review drove the cost of the first fix, which suppressed the
    # queued rows entirely whenever any card existed: one unrelated card hid
    # two real acceptance rows. Both are named, separately, with the overlap
    # stated; no total is asserted that neither read supports.
    root = git_repo(tmp_path)
    monkeypatch.setattr(drv, "_pending_cards", lambda _root: ["one waiting card"])

    line = drv._surface_banner(root, ["WI-600", "WI-601"])

    assert "1 acceptance(s) waiting in open-items.html" in line, line
    assert "2 queued acceptance row(s) on the frontier" in line, line
    assert "the two reads may name the same row" in line, line
    # never summed: 1 card + 2 rows must not be reported as 3 of anything
    assert "3" not in line, line

    # ...and with nothing queued, the cards arm is still exactly the classic
    # line the ruled amendment names.
    assert drv._surface_banner(root, []) == (
        "queue drained - 1 acceptance(s) waiting in open-items.html"
    )


# --- the empty-frontier ladder (§A4 amendment, ruled 2026-08-01) ---------------


def census_repo(tmp_path):
    """A drivable repo (declared checks + stub harness) whose registries name
    gaps and whose queue is EMPTY — the rung-1 state."""
    root = git_repo(tmp_path)
    (root / "docs").mkdir(exist_ok=True)
    (root / "docs" / "stack.ini").write_text(
        "[product]\ntest = {py} -m pytest -q\n"
        + MARKER_DECLARATION
        + "[generated]\nPROJECT_STATE.html = trajectory\n",
        encoding="utf-8",
        newline="\n",
    )
    (root / "docs" / "review-policy").write_text("0\n", encoding="utf-8", newline="\n")
    scripts = root / "scripts"
    scripts.mkdir(exist_ok=True)
    (scripts / "trunk_step.py").write_text(
        STUB_TRUNK_STEP, encoding="utf-8", newline="\n"
    )
    (scripts / "check.py").write_text(STUB_CHECK, encoding="utf-8", newline="\n")
    req = root / "docs" / "requirements"
    req.mkdir(parents=True)
    (req / "system-requirements.csv").write_text(
        "SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,"
        "Permutations,Priority,VerificationMethod,Status,Phase,Area,SupersededBy\n"
        "SR-001,Widget,SN-001,Shall widget.,Because.,Widgets.,,1,Test,"
        "Accepted,,,\n",
        encoding="utf-8",
        newline="\n",
    )
    (req / "stakeholder-needs.md").write_text(
        "# Needs\n\nSN-001: The product does a thing.\n",
        encoding="utf-8",
        newline="\n",
    )
    _commit(root, "seed the registries + the stub harness", when=T_CODE)
    return root


def test_empty_frontier_rung_one_mints_gap_rows_then_drives_them(tmp_path, capfd):
    """Implements: TC-143"""
    # Rung 1, LIVE (WI-388): the census is handed to the intake mint, each gap
    # becomes a concrete gap-closure row in ONE bookkeeping commit, and the
    # run KEEPS DRIVING — the same walk-away loop claims, builds and merges
    # the rows it just minted. When the frontier empties again the census
    # still names the gaps (the stub worker fixed nothing), and the dedup
    # answers: every gap already carries a minted row, honest exit 0 — the
    # ladder cannot mint the same gap forever.
    root = census_repo(tmp_path)
    worker = closing_all_worker()

    rc = drv.run(root, drive_args(), worker=worker, tier="smoke")
    assert rc == 0
    out = capfd.readouterr().out
    assert "minted" in out and "gap-closure" in out, out
    assert "WI-388" in out
    # The minted rows were DRIVEN in this same run...
    assert worker.calls, out
    assert list((root / "docs" / "work" / "complete").glob("WI-*.md"))
    # ...the mint was a trunk bookkeeping commit, not a hand write...
    assert "mint: WI-" in _git(root, "log", "--format=%s")
    # ...and the second idle pass deduped rather than re-minting.
    assert "already carry minted rows" in out, out


def test_the_census_mint_refusal_stops_the_run_loudly(tmp_path, capfd, monkeypatch):
    """Implements: TC-143"""
    # A mint that cannot complete must never be driven past: the run stops
    # with the refusal named (the merge-slot arm has the same contract).
    root = census_repo(tmp_path)
    monkeypatch.setattr(
        drv.intake, "mint_gap_rows", lambda *_a, **_k: ([], "the mint REFUSED (stub)")
    )
    rc = drv.run(root, drive_args(), worker=Recorder(), tier="smoke")
    assert rc == 1
    assert "the mint REFUSED (stub)" in capfd.readouterr().err


def test_empty_frontier_rung_two_banner_derives_from_the_shared_pending_read(
    tmp_path, capfd
):
    # Rung 2: census empty but a pending acceptance exists — that is NOT
    # missing work. The banner's count comes from the SAME pending_block(root)
    # read the dashboard and open-items.html share (a Drafted spine row owing an
    # acceptance is one card), so agent-resume and the operator surfaces can never
    # disagree about what is blocking. (A blocked WI carrying a BlockRef used to
    # be that card; the blockref vocabulary retired at WI-553/OI-70, so the
    # surviving operator_card source is the spine arm.)
    root = git_repo(tmp_path)
    req = root / "docs" / "requirements"
    req.mkdir(parents=True, exist_ok=True)
    (req / "system-requirements.csv").write_text(
        "SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,"
        "Permutations,Priority,VerificationMethod,Status,Phase,Area\n"
        "SR-700,Waiting,SN-001,Shall wait.,Because.,Waits.,,1,Test,Drafted,,\n",
        encoding="utf-8",
        newline="\n",
    )
    _commit(root, "file the drafted spine row", when=T_CODE)
    worker = Recorder()

    rc = drv.run(root, drive_args(), worker=worker)
    assert rc == 0
    out = capfd.readouterr().out
    assert "queue drained - 1 acceptance(s) waiting in open-items.html" in out, out
    assert worker.calls == []


# --- the plain-launch seam (IF-015) -------------------------------------------


def test_plain_agent_loop_launch_enters_the_drive_mode(tmp_path, monkeypatch):
    # IF-015 v3: a plain launch (no role flag) DRIVES instead of refusing with
    # the map. On an empty registry that is the drained banner at exit 0 —
    # run as a real subprocess through agent_loop.py, the launcher's own path.
    root = git_repo(tmp_path)
    monkeypatch.setenv("AGENT_CMD", "stub-agent")
    proc = run_py([SCRIPTS / "agent_loop.py", "--root", str(root)], cwd=root)
    out = proc.stdout + proc.stderr
    assert proc.returncode == 0, out
    assert "queue drained" in out
    assert "no role given" not in out


def test_an_explicit_empty_assignment_is_refused_not_driven(tmp_path):
    """Implements: TC-061"""
    # An explicit --wi names the worker role whatever its value. An empty one is
    # an assignment naming no work item, so it is refused by the assignment
    # preflight, by name, and never read as a plain launch: no dispatch lock,
    # no claim commit, no branch, no worktree and no provider launch, although
    # a ready row sits on the frontier for a drive to claim.
    root = tmp_path / "repo"
    root.mkdir()
    git_repo(root)
    write_spec(root, "queued", "WI-401", specref="seed.txt")
    _commit(root, "file WI-401", when=T_CODE)
    head = _git(root, "rev-parse", "HEAD").strip()
    launched = tmp_path / "provider-launched"
    provider = tmp_path / "provider.py"
    provider.write_text(
        "import pathlib\npathlib.Path({!r}).write_text('launched')\n".format(
            str(launched)
        ),
        encoding="utf-8",
    )
    agent_cmd = '"{}" "{}" {{prompt}}'.format(sys.executable, provider)
    proc = run_py(
        [SCRIPTS / "agent_loop.py", "--root", str(root), "--wi", ""]
        + ["--agent-cmd", agent_cmd, "--max-iterations", "1", "--pause", "0"],
        cwd=root,
    )
    out = proc.stdout + proc.stderr
    assert proc.returncode == drv.ac.EXIT_PREFLIGHT, out
    assert "--wi takes exactly one WI-### id; got ''" in out, out
    assert not (root / "out" / "agent-loop.lock").exists(), out
    assert _git(root, "rev-parse", "HEAD").strip() == head, out
    assert (root / "docs" / "work" / "queued" / "WI-401-widget.md").is_file()
    assert _git(root, "branch", "--format=%(refname:short)").split() == ["main"]
    assert len(_git(root, "worktree", "list").splitlines()) == 1
    assert not launched.exists(), out


def test_a_review_owed_worker_stays_parked_and_the_next_cycle_resumes_it(
    tmp_path, capfd
):
    # C2 (docs/plans/2026-08-30-stall-guard-plan.md): exit 9 is NOT a decided
    # outcome — the lane parks with its committed work (no handback report,
    # spec still in active/) and the next cycle resumes it; the dispatcher's
    # own trunk-unmoved stall guard still bounds a lane that never lands its
    # round, WITHOUT closing it partial.
    root = parked_repo(tmp_path)
    worker = Recorder(outcomes=(drv.ac.EXIT_REVIEW_OWED, drv.ac.EXIT_REVIEW_OWED))

    rc = drv.run(root, drive_args(stall_limit=2), worker=worker)
    assert rc == 4
    captured = capfd.readouterr()
    assert "REVIEW OWED" in captured.out
    assert "STALL" in captured.err
    assert len(worker.calls) == 2
    assert (root / "docs" / "work" / "active" / "wi-401" / "WI-401-widget.md").is_file()
    assert not (root / "docs" / "handbacks").exists()
    assert "wi-401" in _git(root, "branch", "--format=%(refname:short)")


def test_a_preflight_refusal_parks_the_lane_instead_of_committing_its_residue(
    tmp_path, capfd
):
    # 2026-09-04. `EXIT_PREFLIGHT` used to sit in `_WORKER_OUTCOMES`, so a
    # worker that could not even START was handed back: the lane's uncommitted
    # residue was committed as "the work so far, committed as-is (partial
    # close)" and every claimed row moved to the TERMINAL `partial/`. Measured
    # on a four-row spine batch whose resumed preflight refused three rows the
    # LANE ITSELF had closed — an outcome recorded for a failure the lane could
    # not have caused. A preflight refusal is evidence about the launch, not
    # about the work, so it parks exactly like a crash.
    root = parked_repo(tmp_path)
    worker = Recorder(outcomes=(2, 2))

    rc = drv.run(root, drive_args(stall_limit=2), worker=worker)
    assert rc == 4  # the stall guard bounds it, as it bounds a crash loop
    err = capfd.readouterr().err
    assert "REFUSED ITS PREFLIGHT (exit 2)" in err and "STALL" in err
    assert len(worker.calls) == 2
    # NOTHING was closed on its behalf: the claim is still in active/, no
    # `partial/` move, no close report.
    assert (root / "docs" / "work" / "active" / "wi-401" / "WI-401-widget.md").is_file()
    assert not (root / "docs" / "work" / "partial").exists()
    assert not (root / "docs" / "handbacks").exists()


def test_a_code_restart_parks_the_assignment_without_a_handback(
    tmp_path, capfd, monkeypatch
):
    """Implements: TC-028"""
    root = parked_repo(tmp_path)
    worker = Recorder(outcomes=(drv.ac.EXIT_RESTART,))
    monkeypatch.setattr(drv.ac, "running_scripts_moved", lambda: False)

    rc = drv.run(root, drive_args(), worker=worker)

    assert rc == drv.ac.EXIT_RESTART
    assert len(worker.calls) == 1
    assert (root / "docs" / "work" / "active" / "wi-401" / "WI-401-widget.md").is_file()
    assert not (root / "docs" / "work" / "partial").exists()
    assert not (root / "docs" / "handbacks").exists()
    assert "restart the coordinator" in capfd.readouterr().err


def test_code_drift_stops_before_a_new_claim(tmp_path, monkeypatch):
    """Implements: TC-028"""
    root = git_repo(tmp_path)
    queued = write_spec(root, "queued", "WI-401", specref="seed.txt")
    _commit(root, "file WI-401", when=T_CODE)
    worker = Recorder()
    monkeypatch.setattr(drv.ac, "running_scripts_moved", lambda: True)

    rc = drv.run(root, drive_args(), worker=worker)

    assert rc == drv.ac.EXIT_RESTART
    assert worker.calls == []
    assert queued.is_file()
    assert "wi-401-widget" not in _git(root, "branch", "--format=%(refname:short)")


def test_restart_drain_preserves_other_finished_lane_for_fresh_code(
    tmp_path, monkeypatch
):
    """Implements: TC-028"""
    root = git_repo(tmp_path)
    for wid in ("WI-401", "WI-402"):
        write_spec(root, "queued", wid, specref="seed.txt")
    _commit(root, "file two lanes", when=T_CODE)
    calls = []

    def worker(root_, branch, wi_id, _args):
        calls.append((branch, wi_id))
        if wi_id == "WI-401":
            return drv.ac.EXIT_RESTART
        wt, err = drv.integrate.lane_worktree(root_, branch)
        assert err is None, err
        spec = next((wt / "docs" / "work" / "active" / branch).glob("WI-*.md"))
        dst = wt / "docs" / "work" / "complete" / spec.name
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(spec.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
        _git(wt, "rm", "-q", "docs/work/active/{}/{}".format(branch, spec.name))
        _commit(wt, "finish the sibling lane", when=T_LATER)
        return drv.ac.EXIT_DONE

    monkeypatch.setattr(drv.ac, "running_scripts_moved", lambda: False)
    monkeypatch.setattr(
        drv.lane,
        "spawn_refresh",
        lambda *_a, **_k: (_ for _ in ()).throw(AssertionError("started refresh")),
    )
    monkeypatch.setattr(
        drv.integrate,
        "integrate",
        lambda *_a, **_k: (_ for _ in ()).throw(AssertionError("integrated stale")),
    )

    rc = drv.run(root, drive_args(lanes=2), worker=worker)

    assert rc == drv.ac.EXIT_RESTART
    assert len(calls) == 2
    assert _git(
        root,
        "show",
        "wi-402-widget:docs/work/complete/WI-402-widget.md",
    )
    assert (root / "docs" / "work" / "active" / "wi-402-widget").is_dir()
    assert not (root / "docs" / "handbacks").exists()


def test_a_code_changing_integration_stops_the_next_lane_before_acceptance(
    tmp_path, monkeypatch
):
    root = git_repo(tmp_path)
    for wid in ("WI-401", "WI-402"):
        write_spec(root, "queued", wid, specref="seed.txt")
    _commit(root, "file two finishable lanes", when=T_CODE)
    worker_calls = []
    integrated = []
    moved = {"now": False}

    class FinishedRefresh:
        def poll(self):
            return 0

    def integrate_one(_root, _tier, branches=None):
        integrated.extend(branches or ())
        moved["now"] = True
        return 0

    monkeypatch.setattr(drv.ac, "running_scripts_moved", lambda: moved["now"])
    monkeypatch.setattr(drv.lane, "spawn_refresh", lambda *_a, **_k: FinishedRefresh())
    monkeypatch.setattr(drv.integrate, "integrate", integrate_one)

    rc = drv.run(
        root,
        drive_args(lanes=2),
        worker=closing_all_worker(worker_calls),
    )

    assert rc == drv.ac.EXIT_RESTART
    assert len(worker_calls) == 2
    assert integrated == ["wi-401-widget"]
    assert _git(
        root,
        "show",
        "wi-402-widget:docs/work/complete/WI-402-widget.md",
    )
    assert (root / "docs" / "work" / "active" / "wi-402-widget").is_dir()


# --- the consolidation census's trigger (the 2026-09-02 restructure plan §1.3)


def overlapping_queue_repo(tmp_path):
    """A drivable repo whose QUEUE holds an overlapping cluster — the state the
    consolidation census exists to find."""
    root = census_repo(tmp_path)
    plans = root / "docs" / "plans"
    plans.mkdir(parents=True, exist_ok=True)
    (plans / "one.md").write_text("# one\n", encoding="utf-8", newline="\n")
    queued = root / "docs" / "work" / "queued"
    queued.mkdir(parents=True, exist_ok=True)
    (queued.parent / "README.md").write_text(
        "# the work registry\n", encoding="utf-8", newline="\n"
    )
    for wid, title in (("WI-401", "harden the widget"), ("WI-402", "test the widget")):
        (queued / "{}-{}.md".format(wid, wid.lower())).write_text(
            "+++\n"
            'id = "{}"\n'
            'title = "{}"\n'
            'workstream = "process"\n'
            "sr_refs = []\n"
            "needs = []\n"
            'safety_class = "ordinary"\n'
            'buildtier = "medium"\n'
            'specref = "docs/plans/one.md"\n'
            "+++\n"
            "\n## Context\n\nctx\n"
            "\n## Done-when\n\n1. Deliver {}.\n".format(wid, title, wid),
            encoding="utf-8",
            newline="\n",
        )
    _commit(root, "seed an overlapping queue", when=T_CODE)
    return root


def test_the_dispatcher_mints_the_consolidation_row_for_an_overlapping_queue(
    tmp_path, capfd
):
    # Done-when 2's TRIGGER, live. The census was inert for one review round:
    # `mint_consolidation` existed and nothing called it, so the plan's whole
    # acceptance path was unreachable from a run. It is called at the top of a
    # tick — after the parked arm, before the frontier is loaded — so the row it
    # mints is on the frontier this same tick.
    root = overlapping_queue_repo(tmp_path)
    worker = closing_all_worker()

    rc = drv.run(root, drive_args(), worker=worker, tier="smoke")
    assert rc == 0
    out = capfd.readouterr().out
    assert "consolidation census - minted" in out, out
    rows = {
        r["WI-ID"]: r
        for r in load_script("agent_common").read_spec_rows(root / "docs" / "work")
    }
    minted = [r for r in rows.values() if r["Brief"] == "consolidate"]
    seeded = [
        r for r in minted if sorted(r["Adjudicates"].split(";")) == ["WI-401", "WI-402"]
    ]
    assert len(seeded) == 1, sorted((r["WI-ID"], r["Adjudicates"]) for r in minted)
    assert seeded[0]["SafetyClass"] == "adjudication"
    assert seeded[0]["Priority"] == "9"
    assert seeded[0]["Digests"]
    # EXACTLY ONE PER QUEUE STATE, not exactly one per run, and the difference
    # is the design rather than a leak: this driving run also mints gap-closure
    # rows, which share the SR registry as their spec of record, so the census
    # legitimately asks about that new cluster too. What must never happen is a
    # second row over a state already judged — assert that directly.
    digests = [r["Digests"] for r in minted]
    assert len(digests) == len(set(digests)), digests


def test_a_consolidation_census_refusal_stops_the_cycle_with_exit_one(
    tmp_path, capfd, monkeypatch
):
    # Same contract as the gap census's mint arm: a mint that cannot complete is
    # never driven past.
    root = overlapping_queue_repo(tmp_path)
    monkeypatch.setattr(
        drv.intake,
        "mint_consolidation",
        lambda *_a, **_k: ([], "the consolidation mint REFUSED (stub)"),
    )
    rc = drv.run(root, drive_args(), worker=Recorder(), tier="smoke")
    assert rc == 1
    assert "the consolidation mint REFUSED (stub)" in capfd.readouterr().err
