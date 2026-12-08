"""The coordinator context guard (WI-822): occupancy, the lease, the drain
latch, the claim boundary, the hooks and the relaunch, all in-process.

The built transcripts use the record shapes of a Claude Code 2.1.285
transcript (`CLAUDE_CODE_VERSION`, stamped into each record the way a real one
carries it): the assistant record and its `message.usage`, and the
`parentUuid` chain. The compaction case is also read from a RECORDED fixture,
`fixtures/coordinator_guard/compaction-manual-2.1.289.jsonl`: a real two-turn
Claude Code 2.1.289 session, a manual `/compact`, then one more turn,
sanitized (neutral paths and identity; attachment text over 2,000 characters
replaced by same-length filler) with every record shape, field and usage
number otherwise kept. Its boundary is `type: system`, `subtype:
compact_boundary`, `parentUuid: null`, and the messages it preserves are named
by uuid in `compactMetadata.preservedMessages`, not written again after it.
Subprocess routes (the CLI, a wrapper, the launchers, real git close-out) are
in test_coordinator_guard_e2e.py.
"""

import ast
import json
import os
import re
import sys
import threading
from pathlib import Path

import pytest

from conftest import ROOT, SCRIPTS, hooked_checkout, load_script

pytestmark = pytest.mark.smoke

RECORDED = Path(__file__).parent / "fixtures" / "coordinator_guard"
REAL_COMPACTION = RECORDED / "compaction-manual-2.1.289.jsonl"

guard = load_script("coordinator_guard")
integ = load_script("integrate")

CLAUDE_CODE_VERSION = "2.1.285"
COORD = "c0c0c0c0-0000-4000-8000-000000000001"
OTHER = "0be70be7-0000-4000-8000-000000000002"
WINDOW = 1000


# --- transcript fixtures -------------------------------------------------------


class Transcript:
    """A version-stamped transcript builder: each record names its parent."""

    def __init__(self, path, session=COORD):
        self.path = Path(path)
        self.session = session
        self.records = []
        self.n = 0

    def _add(self, record, parent="last"):
        self.n += 1
        uid = "u-{:04d}".format(self.n)
        if parent == "last":
            parent = self.records[-1]["uuid"] if self.records else None
        base = {
            "parentUuid": parent,
            "isSidechain": False,
            "uuid": uid,
            "sessionId": self.session,
            "version": CLAUDE_CODE_VERSION,
        }
        base.update(record)
        self.records.append(base)
        self.write()
        return uid

    def user(self, parent="last"):
        return self._add({"type": "user", "message": {"role": "user"}}, parent)

    def reply(self, inp, read=0, create=0, parent="last", **extra):
        usage = {
            "input_tokens": inp,
            "cache_creation_input_tokens": create,
            "cache_read_input_tokens": read,
            "output_tokens": 5,
        }
        message = {"model": "claude-opus-5-5", "role": "assistant", "usage": usage}
        message.update(extra)
        return self._add({"type": "assistant", "message": message}, parent)

    def boundary(self):
        return self._add(
            {
                "type": "system",
                "subtype": "compact_boundary",
                "compactMetadata": {"trigger": "auto"},
            },
            parent=None,
        )

    def raw(self, record):
        self.records.append(record)
        self.write()

    def write(self, tail=""):
        text = "".join(json.dumps(r) + "\n" for r in self.records)
        self.path.write_text(text + tail, encoding="utf-8")


def make_root(tmp_path, pct=50, window=WINDOW):
    root = tmp_path / "repo"
    (root / "docs").mkdir(parents=True)
    (root / "docs" / "process.toml").write_text(
        "[coordinator]\ncontext_guard_pct = {}\ncontext_window_tokens = {}\n".format(
            pct, window
        ),
        encoding="utf-8",
    )
    return hooked_checkout(root)  # the take refuses a checkout without hooks


@pytest.fixture
def root(tmp_path):
    return make_root(tmp_path)


@pytest.fixture
def tx(tmp_path):
    t = Transcript(tmp_path / "coord.jsonl")
    t.user()
    t.reply(100, read=50, create=50)  # 200 tokens = 20%
    return t


def held(root, tx):
    assert guard.take(root, COORD, str(tx.path)) is None
    return guard._load(guard.lease_dir(root))


def ev(event, session=COORD, transcript=None, **extra):
    payload = {
        "hook_event_name": event,
        "session_id": session,
        "transcript_path": str(transcript) if transcript else None,
        "cwd": ".",
    }
    payload.update(extra)
    return payload


def events(root):
    path = guard.lease_dir(root) / "events.jsonl"
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines()]


ENV = {guard.SESSION_ENV: COORD}


# --- occupancy -------------------------------------------------------------------


def test_occupancy_counts_input_cache_read_and_cache_creation(tx):
    """Implements: TC-315"""
    reading = guard.read_occupancy(str(tx.path), WINDOW)
    assert (reading.tokens, reading.pct, reading.note) == (200, 20.0, "")


def test_a_branched_transcript_reads_the_live_branch(tmp_path):
    """Implements: TC-315"""
    t = Transcript(tmp_path / "b.jsonl")
    fork = t.user()
    t.reply(900)  # the abandoned branch, written first
    t.user(parent=fork)  # the rewind: a new branch from the fork point
    t.reply(300)
    assert guard.read_occupancy(str(t.path), WINDOW).tokens == 300


def test_a_sidechain_record_is_never_the_live_tip(tmp_path):
    """Implements: TC-315"""
    t = Transcript(tmp_path / "s.jsonl")
    t.user()
    t.reply(300)
    t.raw(dict(t.records[-1], uuid="side", isSidechain=True, parentUuid="u-0001"))
    t.records[-1]["message"] = dict(
        t.records[-1]["message"], usage={"input_tokens": 999}
    )
    t.write()
    assert guard.read_occupancy(str(t.path), WINDOW).tokens == 300


def test_after_compaction_only_usage_after_the_last_boundary_counts(tmp_path):
    """Implements: TC-315"""
    t = Transcript(tmp_path / "c.jsonl")
    t.user()
    t.reply(900)
    t.boundary()
    t.user()
    unknown = guard.read_occupancy(str(t.path), WINDOW)
    assert unknown.pct is None and "compaction" in unknown.note
    t.reply(120)
    assert guard.read_occupancy(str(t.path), WINDOW).tokens == 120


def _recorded():
    text = REAL_COMPACTION.read_text(encoding="utf-8")
    return [json.loads(x) for x in text.splitlines()]


def _recorded_prefix(tmp_path, upto):
    """The recorded transcript's first `upto` records, as a file."""
    lines = REAL_COMPACTION.read_text(encoding="utf-8").splitlines(keepends=True)
    path = tmp_path / "prefix-{}.jsonl".format(upto)
    path.write_text("".join(lines[:upto]), encoding="utf-8", newline="")
    return path


def test_the_recorded_compaction_fixture_is_claude_code_2_1_289():
    """Implements: TC-315"""
    records = _recorded()
    assert {r["version"] for r in records if "version" in r} == {"2.1.289"}
    (boundary,) = [r for r in records if r.get("subtype") == "compact_boundary"]
    assert boundary["type"] == "system" and boundary["parentUuid"] is None
    assert boundary["compactMetadata"]["trigger"] == "manual"


def test_a_recorded_compaction_reads_the_reply_after_the_boundary():
    """Implements: TC-315"""
    reading = guard.read_occupancy(str(REAL_COMPACTION), 200_000)
    assert reading.tokens == 10 + 30430 + 5723  # the post-compaction reply


def test_a_recorded_compaction_never_reads_a_preserved_messages_old_usage(tmp_path):
    """Until the first reply after the boundary, the messages the compaction
    preserved (named by uuid, not rewritten) keep their pre-compaction usage;
    the live branch stops at the boundary, so the reading is unknown rather
    than that stale number.

    Implements: TC-315
    """
    records = _recorded()
    at = next(
        i for i, r in enumerate(records) if r.get("subtype") == "compact_boundary"
    )
    reply = next(
        i for i, r in enumerate(records) if i > at and r.get("type") == "assistant"
    )
    kept = set(records[at]["compactMetadata"]["preservedMessages"]["uuids"])
    stale = [r for r in records if r.get("uuid") in kept and r["type"] == "assistant"]
    assert stale[-1]["message"]["usage"]["cache_read_input_tokens"] == 35551
    reading = guard.read_occupancy(str(_recorded_prefix(tmp_path, reply)), 200_000)
    assert reading.pct is None and "compaction" in reading.note
    before = guard.read_occupancy(str(_recorded_prefix(tmp_path, at)), 200_000)
    assert before.tokens == 10 + 35551 + 242


def test_after_a_resume_the_newest_usage_counts_whatever_session_wrote_it(tmp_path):
    """Implements: TC-315"""
    t = Transcript(tmp_path / "r.jsonl", session="before-resume")
    t.user()
    t.reply(700)
    t.session = "after-resume"
    t.user()
    t.reply(450)
    assert guard.read_occupancy(str(t.path), WINDOW).tokens == 450


def test_malformed_and_partial_usage_is_skipped_to_the_newest_valid(tmp_path):
    """Implements: TC-315"""
    t = Transcript(tmp_path / "m.jsonl")
    t.user()
    t.reply(400)
    t.reply("lots")  # a non-integer field
    t.reply(0)  # a zero total is no reading
    t.reply(50, model="<synthetic>")  # an error stand-in
    t.raw(
        {
            "type": "assistant",
            "uuid": "u-x",
            "parentUuid": t.records[-1]["uuid"],
            "message": {"usage": {"cache_read_input_tokens": 3}},
        }
    )  # no input_tokens
    t.write(tail='{"type": "assistant", "uuid": "u-partial", "mess')  # torn last line
    assert guard.read_occupancy(str(t.path), WINDOW).tokens == 400


def test_no_valid_usage_reads_unknown_never_zero(tmp_path):
    """Implements: TC-315"""
    t = Transcript(tmp_path / "n.jsonl")
    t.user()
    t.reply(0)
    reading = guard.read_occupancy(str(t.path), WINDOW)
    assert reading.pct is None and reading.tokens is None and not reading.known
    assert guard.read_occupancy(None, WINDOW).pct is None
    assert guard.read_occupancy(str(tmp_path / "absent.jsonl"), WINDOW).pct is None


def test_admission_compares_unrounded_occupancy(tmp_path):
    """Implements: TC-315"""
    root = make_root(tmp_path, pct=50, window=1_000_000)
    t = Transcript(tmp_path / "edge.jsonl")
    t.user()
    t.reply(499_600)  # 49.96%: displays as 50.0, must not latch
    assert guard.take(root, COORD, str(t.path)) is None
    assert guard.claim_refusal(root, env=ENV) is None
    assert guard.read_occupancy(str(t.path), 1_000_000).pct < 50
    t.reply(500_000)
    assert "drain mode is latched" in guard.claim_refusal(root, env=ENV)


def test_a_mismatched_window_is_flagged_with_its_percent(tmp_path):
    """Implements: TC-315"""
    t = Transcript(tmp_path / "w.jsonl")
    t.user()
    t.reply(1500)
    reading = guard.read_occupancy(str(t.path), WINDOW)
    assert reading.pct == 150.0 and "window mismatch" in reading.note


def test_the_reader_reads_the_tail_and_widens_only_to_resolve(tmp_path, monkeypatch):
    """Implements: TC-315"""
    t = Transcript(tmp_path / "big.jsonl")
    t.user()
    t.reply(333)
    for _ in range(200):
        t.user()  # a long run of records without usage
    sizes = []
    real = guard._tail_records
    monkeypatch.setattr(
        guard, "_tail_records", lambda p, n: sizes.append(n) or real(p, n)
    )
    assert guard.read_occupancy(str(t.path), WINDOW, tail_bytes=512).tokens == 333
    assert sizes[0] == 512 and len(sizes) > 1
    sizes.clear()
    t.reply(10)
    guard.read_occupancy(str(t.path), WINDOW, tail_bytes=512)
    assert sizes == [512]


# --- dials -----------------------------------------------------------------------


def test_the_dials_are_declared_here_and_in_the_template():
    import tomllib

    live = tomllib.loads((ROOT / "docs" / "process.toml").read_text("utf-8"))
    tmpl = tomllib.loads(
        (ROOT / "project-trajectory" / "process.toml.template").read_text("utf-8")
    )
    assert live["coordinator"] == {
        "context_guard_pct": 50,
        "context_window_tokens": 1000000,
    }
    assert tmpl["coordinator"]["context_guard_pct"] == 0
    assert guard.guard_config(ROOT) == guard.GuardConfig(50, 1000000)


@pytest.mark.parametrize("threshold", ['"half"', "-5", "150"])
def test_a_malformed_threshold_leaves_the_guard_off(tmp_path, threshold):
    """Implements: TC-317"""
    # A wrong-typed, a negative and an over-100 threshold each read as off.
    root = tmp_path / "r"
    (root / "docs").mkdir(parents=True)
    (root / "docs" / "process.toml").write_text(
        "[coordinator]\ncontext_guard_pct = {}\ncontext_window_tokens = -1\n".format(
            threshold
        ),
        encoding="utf-8",
    )
    assert guard.guard_config(root) == guard.GuardConfig(0, guard.DEFAULT_WINDOW)


def test_off_means_off_claims_pass_and_hooks_do_nothing(tmp_path, tx):
    """Implements: TC-317"""
    root = make_root(tmp_path, pct=0)
    assert guard.claim_refusal(root, env={}) is None
    for name in sorted(guard.MONITORED | {"SessionStart", "PreCompact", "SessionEnd"}):
        assert (
            guard.hook(ev(name, transcript=tx.path, reason="logout"), root, env={})
            is None
        )
    assert not (root / "out").exists()


# --- identity and the lease -----------------------------------------------------


def test_a_subagent_and_another_sessions_hook_calls_are_no_ops(root, tx):
    """Implements: TC-316"""
    held(root, tx)
    tx.reply(900)  # over the threshold
    sub = ev("PostToolUse", transcript=tx.path, agent_id="a1", agent_type="Explore")
    other = ev("PostToolUse", session=OTHER, transcript=tx.path)
    foreign_tx = ev("PostToolUse", transcript=tx.path.with_name("sub.jsonl"))
    for payload in (sub, other, foreign_tx):
        assert guard.hook(payload, root, env={}) is None
    assert not guard._load(guard.lease_dir(root)).get("draining")
    respelled = ev(
        "PostToolUse", transcript=str(tx.path.parent / "x" / ".." / tx.path.name)
    )
    assert guard.hook(respelled, root, env={}) is not None  # one file, spelled apart


def test_a_silent_live_holder_keeps_the_lease_however_long_it_is_quiet(root, tx):
    """Implements: TC-316"""
    lease = held(root, tx)
    lease["taken_at"] = "2000-01-01T00:00:00Z"  # silent for decades
    guard._save(guard.lease_dir(root), lease)
    refusal = guard.take(root, OTHER)
    assert COORD in refusal and "release" in refusal
    assert guard._load(guard.lease_dir(root))["holder"] == COORD


def test_a_non_holders_claim_refuses_naming_the_holder_and_the_release(root, tx):
    """Implements: TC-316, TC-132"""
    held(root, tx)
    refusal = guard.claim_refusal(root, env={guard.SESSION_ENV: OTHER})
    assert COORD in refusal and "coordinator_guard.py release" in refusal
    assert "unknown" in guard.claim_refusal(root, env={})


def test_a_claim_names_its_caller_by_claude_code_session_id(root, tx):
    """Implements: TC-533"""
    # The literal key the agent CLI exports, never guard.SESSION_ENV, so a
    # renamed constant fails here.
    held(root, tx)
    assert guard.claim_refusal(root, env={"CLAUDE_CODE_SESSION_ID": COORD}) is None
    assert "unknown" in guard.claim_refusal(root, env={"CLAUDE_SESSION_ID": COORD})


def test_the_guard_reads_its_caller_from_the_agent_tools_session_variable(root, tx):
    """Implements: TC-533"""
    # The caller: the agent tool's own session variable, and no other name.
    held(root, tx)
    assert guard.claim_refusal(root, env={"CLAUDE_CODE_SESSION_ID": COORD}) is None
    assert "unknown" in guard.claim_refusal(root, env={"SESSION_ID": COORD})


def test_a_guard_command_reads_its_root_from_the_agent_tools_project_variable(
    tmp_path, monkeypatch
):
    """Implements: TC-534"""
    # The root: the one given, else the tool's project-root variable, else the
    # working directory.
    given, project, cwd = (tmp_path / n for n in ("given", "project", "cwd"))
    for d in (given, project, cwd):
        d.mkdir()
    monkeypatch.chdir(cwd)
    monkeypatch.setenv("CLAUDE_PROJECT_DIR", str(project))
    assert guard._root(str(given)) == given.resolve()
    assert guard._root(None) == project.resolve()
    monkeypatch.delenv("CLAUDE_PROJECT_DIR")
    assert guard._root(None) == cwd.resolve()


def test_with_no_lease_held_a_claim_refuses_naming_the_take(root):
    """Implements: TC-316, TC-132"""
    refusal = guard.claim_refusal(root, env=ENV)
    assert "no coordinator lease" in refusal and "coordinator_guard.py take" in refusal


def test_the_holders_claim_below_threshold_passes(root, tx):
    """Implements: TC-316"""
    held(root, tx)
    assert guard.claim_refusal(root, env=ENV) is None


def test_the_operators_release_frees_the_lease_and_is_recorded(root, tx):
    """Implements: TC-316"""
    held(root, tx)
    assert guard.release(root, "") is not None
    assert guard.release(root, "the session crashed before SessionEnd") is None
    assert guard._load(guard.lease_dir(root)) == {}
    last = events(root)[-1]
    assert last["event"] == "release" and last["was"] == COORD
    assert last["reason"] == "the session crashed before SessionEnd"
    assert guard.take(root, OTHER) is None


def test_the_relaunched_successor_takes_the_lease_at_session_start(root, tx):
    """Implements: TC-316, TC-318"""
    lease = held(root, tx)
    lease.update(draining=True, successor_token="tok")
    guard._save(guard.lease_dir(root), lease)
    wrong = guard.hook(
        ev("SessionStart", session=OTHER), root, env={guard.TAKE_ENV: "nope"}
    )
    assert wrong is None and guard._load(guard.lease_dir(root))["holder"] == COORD
    out = guard.hook(
        ev("SessionStart", session=OTHER, transcript="next.jsonl", source="startup"),
        root,
        env={guard.TAKE_ENV: "tok"},
    )
    assert "coordinator lease" in out["hookSpecificOutput"]["additionalContext"]
    lease = guard._load(guard.lease_dir(root))
    assert (lease["holder"], lease["draining"], lease["successor_token"]) == (
        OTHER,
        False,
        None,
    )
    assert [e["event"] for e in events(root)][-2:] == ["take-refused", "take-successor"]


def test_the_successor_takes_the_lease_through_pt_coordinator_take(root, tx):
    """Implements: TC-318"""
    # The literal key both launchers export, never guard.TAKE_ENV.
    lease = held(root, tx)
    lease.update(successor_token="tok")
    guard._save(guard.lease_dir(root), lease)
    guard.hook(
        ev("SessionStart", session=OTHER), root, env={"PT_COORDINATOR_TAKE": "tok"}
    )
    assert guard._load(guard.lease_dir(root))["holder"] == OTHER


# --- the drain latch ---------------------------------------------------------------


def test_the_latch_holds_after_a_compaction_drops_the_reading(root, tx):
    """Implements: TC-316"""
    held(root, tx)
    tx.reply(600)
    assert "drain mode is latched" in guard.claim_refusal(root, env=ENV)
    tx.boundary()
    tx.user()
    tx.reply(50)  # 5% after the compaction
    assert guard.read_occupancy(str(tx.path), WINDOW).pct == 5.0
    assert "drain mode is latched" in guard.claim_refusal(root, env=ENV)
    # The holder's hook re-reads every turn: the lower reading must not unlatch.
    guard.hook(ev("PostToolUse", transcript=tx.path), root, env={})
    assert guard._load(guard.lease_dir(root))["draining"] is True
    assert "drain mode is latched" in guard.claim_refusal(root, env=ENV)


def test_the_latch_survives_a_resumed_session_and_is_restated(root, tx):
    """Implements: TC-316"""
    held(root, tx)
    tx.reply(600)
    guard.hook(ev("PreToolUse", transcript=tx.path), root, env={})
    tx.session = "resumed"
    tx.reply(10)
    out = guard.hook(
        ev("SessionStart", transcript=tx.path, source="resume"), root, env={}
    )
    assert "drain mode is latched" in out["hookSpecificOutput"]["additionalContext"]
    assert guard._load(guard.lease_dir(root))["draining"] is True
    assert guard.claim_refusal(root, env=ENV) is not None


def test_only_the_operators_recorded_clear_or_the_successor_unlatches(root, tx):
    """Implements: TC-316"""
    held(root, tx)
    tx.reply(600)
    guard.claim_refusal(root, env=ENV)
    assert guard.take(root, COORD) is None  # a re-take is not a clear
    assert guard._load(guard.lease_dir(root))["draining"] is True
    assert guard.clear(root, "") is not None
    assert guard.clear(root, "measured wrong window") is None
    assert guard._load(guard.lease_dir(root))["draining"] is False
    last = events(root)[-1]
    assert last["event"] == "clear" and last["reason"] == "measured wrong window"


@pytest.mark.parametrize(
    "event",
    ["PreToolUse", "PostToolUse", "PostToolUseFailure", "UserPromptSubmit", "Stop"],
)
def test_the_instruction_comes_once_at_the_latch_then_bounded_reminders(
    root, tx, event, monkeypatch
):
    """Implements: TC-316"""
    monkeypatch.setattr(guard, "REMINDER_EVERY", 3)
    held(root, tx)
    assert guard.hook(ev(event, transcript=tx.path), root, env={}) is None  # 20%
    tx.reply(500)
    first = guard.hook(ev(event, transcript=tx.path), root, env={})
    assert first["hookSpecificOutput"]["hookEventName"] == event
    assert first["hookSpecificOutput"]["additionalContext"].startswith(
        "COORDINATOR CONTEXT GUARD: this session's context reached 50.0%"
    )
    outs = [guard.hook(ev(event, transcript=tx.path), root, env={}) for _ in range(9)]
    said = [o["hookSpecificOutput"]["additionalContext"] for o in outs if o]
    assert [bool(o) for o in outs] == [False, False, True] * 3
    assert all(s.startswith("COORDINATOR CONTEXT GUARD reminder") for s in said)
    assert [e["event"] for e in events(root)].count("latch") == 1


@pytest.mark.parametrize("event", ["PostToolUse", "PostToolUseFailure"])
def test_a_tool_outside_the_matcher_latches_at_its_post_tool_event(root, tx, event):
    """A tool the PreToolUse matcher leaves out runs no guard before the call,
    so its call's PostToolUse (or PostToolUseFailure) is where the context is
    measured and the latch instruction injected.

    Implements: TC-316
    """
    matcher = _guard_matcher(KIT_EXAMPLE)
    assert matcher and re.search(matcher, "Read") is None
    held(root, tx)
    tx.reply(500)
    read = {"tool_name": "Read", "tool_input": {"file_path": "x"}}
    out = guard.hook(ev(event, transcript=tx.path, **read), root, env={})
    assert out["hookSpecificOutput"]["hookEventName"] == event
    assert out["hookSpecificOutput"]["additionalContext"].startswith(
        "COORDINATOR CONTEXT GUARD: this session's context reached"
    )
    assert guard._load(guard.lease_dir(root))["draining"] is True
    assert [e["event"] for e in events(root)].count("latch") == 1


# --- the claim boundary --------------------------------------------------------------


def _crossing(root, tx):
    """Round 2's sequence: the last measured reply is below the threshold,
    the next reply crosses it, and its first tool call is a claim."""
    held(root, tx)
    assert guard.hook(ev("PostToolUse", transcript=tx.path), root, env={}) is None
    tx.reply(480, read=40)  # 52%: the crossing reply, not yet measured


def test_the_crossing_replys_claim_refuses_via_the_pre_tool_use_reading(
    root, tx, monkeypatch, capsys
):
    """Implements: TC-317"""
    _crossing(root, tx)
    out = guard.hook(
        ev("PreToolUse", transcript=tx.path, tool_name="Bash"), root, env={}
    )
    assert "drain mode is latched" in out["hookSpecificOutput"]["additionalContext"]
    assert (
        "permissionDecision" not in out["hookSpecificOutput"]
    )  # never a spelling rule
    monkeypatch.setenv(guard.SESSION_ENV, COORD)
    capsys.readouterr()
    assert integ.claim(root, "WI-001", "wi-001") == 1
    assert "coordinator guard: drain mode is latched" in capsys.readouterr().err


def test_the_crossing_replys_claim_refuses_with_no_hook_run(
    root, tx, monkeypatch, capsys
):
    """Implements: TC-317"""
    _crossing(root, tx)
    monkeypatch.setenv(guard.SESSION_ENV, COORD)
    assert integ.claim(root, "WI-001", "wi-001") == 1
    err = capsys.readouterr().err
    assert "drain mode is latched" in err
    assert "close out" in err and "request the relaunch" in err  # the recovery
    assert guard._load(guard.lease_dir(root))["latched_pct"] == 52.0


def test_the_live_dispatchers_claim_route_is_untouched(root, tx, monkeypatch, capsys):
    """Implements: TC-317"""
    held(root, tx)
    tx.reply(900)

    def boom(*a, **k):
        raise AssertionError("the dispatcher's route consulted the guard")

    monkeypatch.setattr(integ.coordinator_guard, "claim_refusal", boom)
    integ.claim(root, "WI-001", "wi-001", dispatch_lock_held=True)
    assert "coordinator guard" not in capsys.readouterr().err


def _guard_calls(fn):
    """True when function `fn` calls `coordinator_guard.claim_refusal`."""
    return any(
        isinstance(node, ast.Attribute)
        and node.attr == "claim_refusal"
        and getattr(node.value, "id", "") == "coordinator_guard"
        for node in ast.walk(fn)
    )


def test_only_the_claim_consults_the_guard_so_close_out_passes():
    """Landing, archive, sweep, the scoped-unpause restore and verification
    worktrees never reach the guard: no kit script but `integrate.claim`
    calls it, and the PreToolUse hook never denies a call.

    Implements: TC-317
    """
    sources = {p.stem: p.read_text(encoding="utf-8") for p in SCRIPTS.rglob("*.py")}
    callers = [
        (stem, fn.name)
        for stem, text in sorted(sources.items())
        if stem != "coordinator_guard" and "claim_refusal" in text
        for fn in ast.walk(ast.parse(text))
        if isinstance(fn, ast.FunctionDef) and _guard_calls(fn)
    ]
    assert callers == [("integrate", "claim")]


def test_a_draining_pre_tool_use_never_denies_a_close_out_command(root, tx):
    """Implements: TC-317"""
    held(root, tx)
    tx.reply(900)
    for command in (
        "git worktree add --detach ../verify HEAD",
        "git worktree remove ../verify",
        "git merge --squash wi-001",
        "python project-trajectory/scripts/intake.py sweep",
        "git checkout HEAD~1 -- docs/work/pause",
    ):
        payload = ev(
            "PreToolUse",
            transcript=tx.path,
            tool_name="Bash",
            tool_input={"command": command},
        )
        out = guard.hook(payload, root, env={}) or {"hookSpecificOutput": {}}
        assert "permissionDecision" not in out["hookSpecificOutput"]


# --- compaction telemetry ---------------------------------------------------------------


def test_pre_compact_records_trigger_occupancy_and_guard_state(root, tx):
    """Implements: TC-316"""
    held(root, tx)
    guard.hook(ev("PreCompact", transcript=tx.path, trigger="auto"), root, env={})
    entry = guard._load(guard.lease_dir(root))["compactions"][-1]
    assert entry["trigger"] == "auto" and entry["occupancy"]["tokens"] == 200
    assert (entry["draining"], entry["relaunch_requested"]) == (False, False)
    assert entry["class"] == "missed-threshold"
    assert events(root)[-1]["event"] == "compaction"
    handoff = tx.path.with_name("handoff.md")
    handoff.write_text(HANDOFF, encoding="utf-8")
    assert guard.request_relaunch(root, handoff, COORD) is None
    guard.hook(ev("PreCompact", transcript=tx.path, trigger="manual"), root, env={})
    entry = guard._load(guard.lease_dir(root))["compactions"][-1]
    assert (entry["trigger"], entry["relaunch_requested"]) == ("manual", True)
    assert entry["class"] == "manual"


@pytest.mark.parametrize(
    "entry, expected",
    [
        ({"trigger": "auto", "draining": False}, "missed-threshold"),
        ({"trigger": "manual", "draining": False}, "manual"),
        ({"trigger": "auto", "draining": True}, "during-drain"),
        ({"trigger": "manual", "draining": True}, "during-drain"),
    ],
)
def test_the_handoff_classifies_each_compaction(entry, expected):
    """Implements: TC-316"""
    assert guard.classify_compaction(entry, guard.GuardConfig(50)) == expected


# --- the relaunch -------------------------------------------------------------------------


HANDOFF = "# Handoff\n\n## Session prompt (paste to start the next session)\n\n```text\nYou are the coordinator.\nRead docs/status.md.\n```\n"


def _ready(root, tx, tmp_path):
    held(root, tx)
    handoff = tmp_path / "handoff.md"
    handoff.write_text(HANDOFF, encoding="utf-8")
    assert guard.request_relaunch(root, handoff, COORD) is None
    return handoff


class Launches:
    def __init__(self, fail=False):
        self.calls = []
        self.fail = fail

    def __call__(self, repo_root, prompt_file, token):
        if self.fail:
            raise OSError("no console")
        self.calls.append(
            (repo_root, Path(prompt_file).read_text(encoding="utf-8"), token)
        )


def test_the_session_prompt_is_the_fenced_block_under_its_heading(tmp_path):
    """Implements: TC-318"""
    path = tmp_path / "h.md"
    path.write_text(HANDOFF, encoding="utf-8")
    assert (
        guard.session_prompt(path) == "You are the coordinator.\nRead docs/status.md."
    )
    path.write_text("# Handoff\n\n```text\nnot a prompt\n```\n", encoding="utf-8")
    assert guard.session_prompt(path) is None


def test_a_heading_inside_the_prompt_fence_is_prompt_text(tmp_path):
    """Implements: TC-318"""
    path = tmp_path / "h.md"
    path.write_text(
        "# Handoff\n\n```sh\n# Session prompt (a comment, not a heading)\n```\n\n"
        "## Session prompt\n\n```text\n# Coordinator role\nRead docs/status.md.\n"
        "## Order\nBuild first.\n```\n",
        encoding="utf-8",
    )
    assert guard.session_prompt(path) == (
        "# Coordinator role\nRead docs/status.md.\n## Order\nBuild first."
    )


def test_only_the_holder_requests_a_relaunch_naming_a_real_handoff(root, tx, tmp_path):
    """Implements: TC-318"""
    held(root, tx)
    handoff = tmp_path / "h.md"
    handoff.write_text(HANDOFF, encoding="utf-8")
    assert "only the lease holder" in guard.request_relaunch(root, handoff, OTHER)
    assert "no session prompt" in guard.request_relaunch(root, tmp_path / "x.md", COORD)
    assert guard.request_relaunch(root, handoff, COORD) is None
    request = json.loads((guard.lease_dir(root) / "relaunch.json").read_text("utf-8"))
    assert set(request) == {"session_id", "repo_root", "handoff", "created"}


def test_a_relaunch_request_whose_write_fails_leaves_no_request(
    root, tx, tmp_path, monkeypatch
):
    """The request is written atomically: a write that fails before its final
    replace leaves no request file and no partial copy beside it.

    Implements: TC-318
    """
    import functools

    held(root, tx)
    handoff = tmp_path / "h.md"
    handoff.write_text(HANDOFF, encoding="utf-8")

    def refuse(_src, _dst):
        raise OSError("replace refused")

    atomic = functools.partial(guard.write_atomic, replace=refuse, attempts=1)
    monkeypatch.setattr(guard, "write_atomic", atomic)
    with pytest.raises(OSError):
        guard.request_relaunch(root, handoff, COORD)
    directory = guard.lease_dir(root)
    assert not (directory / "relaunch.json").exists()
    assert not [p.name for p in directory.iterdir() if "relaunch" in p.name], list(
        directory.iterdir()
    )


# --- the holder's hand-back (WI-842) ---------------------------------------------


def _handoff(tmp_path, text=HANDOFF):
    path = tmp_path / "handoff.md"
    path.write_text(text, encoding="utf-8")
    return path


def test_the_holders_hand_back_frees_the_lease_for_the_next_take(root, tx, tmp_path):
    """Implements: TC-316"""
    held(root, tx)
    handoff = _handoff(tmp_path)
    assert guard.hand_back(root, handoff, COORD) is None
    assert guard._load(guard.lease_dir(root)) == {}
    last = events(root)[-1]
    assert last["event"] == "handback" and last["session"] == COORD
    assert last["handoff"] == str(handoff.resolve())
    assert guard.take(root, OTHER) is None


def test_another_sessions_or_a_promptless_hand_back_is_refused(root, tx, tmp_path):
    """Implements: TC-316"""
    lease = held(root, tx)
    handoff = _handoff(tmp_path)
    bare = tmp_path / "bare.md"
    bare.write_text("# Handoff\n\nNo prompt here.\n", encoding="utf-8")
    for caller in (OTHER, None):
        # a non-holder hears the operator's release whatever handoff it names
        for named in (handoff, bare, tmp_path / "absent.md"):
            refusal = guard.hand_back(root, named, caller)
            assert "only the lease holder" in refusal
            assert "coordinator_guard.py release" in refusal  # the operator releases
    assert "no session prompt" in guard.hand_back(root, bare, COORD)
    assert guard._load(guard.lease_dir(root)) == lease
    assert [e["event"] for e in events(root)] == ["take"]


def test_a_drained_holder_hands_back_and_the_next_take_is_unlatched(root, tx, tmp_path):
    """Implements: TC-316"""
    held(root, tx)
    tx.reply(600)
    guard.claim_refusal(root, env=ENV)
    assert guard._load(guard.lease_dir(root))["draining"] is True
    assert guard.hand_back(root, _handoff(tmp_path), COORD) is None
    assert events(root)[-1]["was_draining"] is True
    assert guard.take(root, OTHER) is None
    assert guard._load(guard.lease_dir(root))["draining"] is False


def test_a_hand_back_with_a_relaunch_requested_is_refused(root, tx, tmp_path):
    """Implements: TC-316"""
    handoff = _ready(root, tx, tmp_path)
    assert "relaunch is requested" in guard.hand_back(root, handoff, COORD)
    assert guard._load(guard.lease_dir(root))["holder"] == COORD


def test_a_previous_holders_request_never_blocks_the_current_holders_hand_back(
    root, tx, tmp_path
):
    """Implements: TC-316"""
    # A requests the relaunch and crashes before SessionEnd; the operator
    # releases A; B takes the lease and closes out without a relaunch.
    handoff = _ready(root, tx, tmp_path)
    assert guard.release(root, "the coordinator crashed before SessionEnd") is None
    assert guard.take(root, OTHER) is None
    assert guard.hand_back(root, handoff, OTHER) is None
    assert guard._load(guard.lease_dir(root)) == {}
    assert events(root)[-1]["event"] == "handback"
    assert guard.take(root, COORD) is None  # the next coordinator needs no release
    # A's superseded request is left for session_end's own refusal path.
    request = json.loads((guard.lease_dir(root) / "relaunch.json").read_text("utf-8"))
    assert request["session_id"] == COORD


def test_with_the_guard_off_a_hand_back_reads_and_writes_nothing(tmp_path):
    """Implements: TC-317"""
    root = make_root(tmp_path, pct=0)
    assert guard.hand_back(root, tmp_path / "absent.md", COORD) is None
    assert not (root / "out").exists()


def test_the_hand_back_command_line_maps_its_result_to_the_exit_code(
    root, tx, tmp_path, capsys
):
    """Implements: TC-318"""
    held(root, tx)
    handoff = str(_handoff(tmp_path))
    argv = ["--root", str(root), "handback", "--handoff", handoff]
    assert guard.main(argv + ["--session", OTHER]) == 1
    assert capsys.readouterr().err.startswith("coordinator guard: only the lease")
    assert guard.main(argv + ["--session", COORD]) == 0
    assert guard._load(guard.lease_dir(root)) == {}


@pytest.mark.parametrize("reason", ["clear", "resume", "", None])
def test_clear_and_resume_never_launch(root, tx, tmp_path, reason):
    """Implements: TC-318"""
    _ready(root, tx, tmp_path)
    launch = Launches()
    guard.hook(ev("SessionEnd", reason=reason), root, env={}, launch=launch)
    assert launch.calls == [] and (guard.lease_dir(root) / "relaunch.json").exists()


@pytest.mark.parametrize("reason", sorted(guard.EXIT_REASONS))
def test_an_exit_launches_once_in_the_declared_root_with_the_prompt(
    root, tx, tmp_path, reason
):
    """Implements: TC-318"""
    _ready(root, tx, tmp_path)
    launch = Launches()
    assert (
        guard.session_end(root, ev("SessionEnd", reason=reason), launch=launch) is True
    )
    assert (
        guard.session_end(root, ev("SessionEnd", reason=reason), launch=launch) is False
    )
    ((where, prompt, token),) = launch.calls
    assert where == Path(root).resolve()
    assert prompt == "You are the coordinator.\nRead docs/status.md."
    assert guard._load(guard.lease_dir(root))["successor_token"] == token


def test_a_non_holders_or_subagents_end_never_launches(root, tx, tmp_path):
    """Implements: TC-318"""
    _ready(root, tx, tmp_path)
    launch = Launches()
    guard.session_end(
        root, ev("SessionEnd", session=OTHER, reason="logout"), launch=launch
    )
    guard.session_end(
        root, ev("SessionEnd", reason="logout", agent_id="a1"), launch=launch
    )
    assert launch.calls == []


def test_two_concurrent_end_handlers_launch_once(root, tx, tmp_path):
    """Implements: TC-318"""
    _ready(root, tx, tmp_path)
    launch = Launches()
    barrier = threading.Barrier(2)

    def end():
        barrier.wait()
        guard.session_end(root, ev("SessionEnd", reason="logout"), launch=launch)

    threads = [threading.Thread(target=end) for _ in range(2)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert len(launch.calls) == 1


def test_a_failed_launch_restores_the_request(root, tx, tmp_path, capsys):
    """Implements: TC-318"""
    _ready(root, tx, tmp_path)
    assert (
        guard.session_end(
            root, ev("SessionEnd", reason="logout"), launch=Launches(fail=True)
        )
        is False
    )
    assert (guard.lease_dir(root) / "relaunch.json").exists()
    assert guard._load(guard.lease_dir(root))["successor_token"] is None
    assert "request restored" in capsys.readouterr().err
    assert events(root)[-1]["event"] == "launch-failed"
    launch = Launches()
    assert (
        guard.session_end(root, ev("SessionEnd", reason="logout"), launch=launch)
        is True
    )


def test_a_launch_failing_with_any_error_restores_the_request(root, tx, tmp_path):
    """Implements: TC-318"""
    _ready(root, tx, tmp_path)

    def broken(repo_root, prompt_file, token):
        raise ValueError("not an OSError")

    end = ev("SessionEnd", reason="logout")
    assert guard.session_end(root, end, launch=broken) is False
    _assert_restored(root)


def _assert_restored(root):
    directory = guard.lease_dir(root)
    assert (directory / "relaunch.json").exists()
    assert not list(directory.glob("relaunch.*.consumed"))
    assert not list(directory.glob("relaunch-prompt.*.txt"))
    assert guard._load(directory)["successor_token"] is None
    assert events(root)[-1]["event"] == "launch-failed"


def test_a_failed_launch_restores_while_another_handler_wants_the_lock(
    root, tx, tmp_path, monkeypatch
):
    """Implements: TC-318"""
    # Sol round 3: restoration that has to reacquire the store lock strands
    # the request when another handler holds it past the wait. The guard's own
    # lock waits are shortened so the contention shows in a fraction of a
    # second; the competitor waits the standard ten seconds.
    _ready(root, tx, tmp_path)
    real_lock = guard.session_keep.dir_lock
    monkeypatch.setattr(
        guard.session_keep, "dir_lock", lambda directory: real_lock(directory, 0.3)
    )
    locked, release = threading.Event(), threading.Event()

    def competitor():
        with real_lock(guard.lease_dir(root)):
            locked.set()
            release.wait(5)

    thread = threading.Thread(target=competitor)
    during_launch = []

    def failing_launch(repo_root, prompt_file, token):
        thread.start()
        during_launch.append(locked.wait(1.0))
        raise OSError("launcher failed while another handler wants the lock")

    try:
        result = guard.session_end(
            root, ev("SessionEnd", reason="logout"), launch=failing_launch
        )
    finally:
        release.set()
        thread.join()
    assert result is False
    assert during_launch == [False]  # the lock is held across the launch
    assert locked.is_set()  # the competitor got it once the handler finished
    monkeypatch.undo()
    _assert_restored(root)
    launch = Launches()
    assert guard.session_end(root, ev("SessionEnd", reason="logout"), launch=launch)
    assert len(launch.calls) == 1


def test_a_failed_prompt_write_restores_the_request(root, tx, tmp_path, monkeypatch):
    """Implements: TC-318"""
    _ready(root, tx, tmp_path)
    real = Path.write_text

    def disk_full(self, *a, **k):
        if self.name.startswith("relaunch-prompt."):
            raise OSError(28, "No space left on device")
        return real(self, *a, **k)

    monkeypatch.setattr(Path, "write_text", disk_full)
    launch = Launches()
    end = ev("SessionEnd", reason="logout")
    assert guard.session_end(root, end, launch=launch) is False
    monkeypatch.undo()
    assert launch.calls == []
    _assert_restored(root)


class Process:
    """A started launcher: `code` is its exit within the grace, or None
    while it is still running."""

    def __init__(self, code):
        self.code = code

    def wait(self, timeout=None):
        if self.code is None:
            raise guard.subprocess.TimeoutExpired("launcher", timeout)
        return self.code


def _real_launch(code):
    def launch(repo_root, prompt_file, token):
        guard.launch_detached(
            repo_root,
            prompt_file,
            token,
            popen=lambda argv, **kw: Process(code),
            os_name="nt",
            grace=0,
        )

    return launch


def test_a_launcher_that_exits_non_zero_restores_the_request(root, tx, tmp_path):
    """Implements: TC-318"""
    _ready(root, tx, tmp_path)
    (root / "scripts").mkdir()
    (root / "scripts" / "coordinator-relaunch.cmd").write_text("", encoding="utf-8")
    end = ev("SessionEnd", reason="logout")
    assert guard.session_end(root, end, launch=_real_launch(42)) is False
    _assert_restored(root)
    assert guard.session_end(root, end, launch=_real_launch(None)) is True
    assert events(root)[-1]["event"] == "launched"


@pytest.mark.parametrize(
    "field, value",
    [
        ("session_id", OTHER),
        ("repo_root", "/elsewhere"),
        ("handoff", "/no/such/handoff.md"),
    ],
)
def test_a_foreign_request_is_refused_and_reported(
    root, tx, tmp_path, capsys, field, value
):
    """Implements: TC-318"""
    _ready(root, tx, tmp_path)
    path = guard.lease_dir(root) / "relaunch.json"
    request = json.loads(path.read_text("utf-8"))
    request[field] = value
    path.write_text(json.dumps(request), encoding="utf-8")
    launch = Launches()
    assert (
        guard.session_end(root, ev("SessionEnd", reason="logout"), launch=launch)
        is False
    )
    assert launch.calls == []
    assert "relaunch refused" in capsys.readouterr().err
    assert events(root)[-1]["event"] == "relaunch-refused"
    assert list(guard.lease_dir(root).glob("relaunch.*.refused"))


def test_a_windows_root_with_spaces_keeps_every_part_quoted(tmp_path):
    root = tmp_path / "root with spaces"
    _, line, _ = guard.launch_command(root, root / "out" / "p.txt", "tok", "nt")
    launcher = root / "scripts" / "coordinator-relaunch.cmd"
    assert " " in str(launcher)
    assert line == 'cmd /d /s /c ""{}" "{}" "{}" "tok""'.format(
        launcher, root, root / "out" / "p.txt"
    )


def test_a_failed_token_save_restores_the_request(root, tx, tmp_path, monkeypatch):
    """Implements: TC-318"""
    _ready(root, tx, tmp_path)
    real = guard._save

    def disk_full(directory, lease):
        if lease.get("successor_token"):
            raise OSError(28, "No space left on device")
        return real(directory, lease)

    monkeypatch.setattr(guard, "_save", disk_full)
    launch = Launches()
    end = ev("SessionEnd", reason="logout")
    assert guard.session_end(root, end, launch=launch) is False
    monkeypatch.undo()
    assert launch.calls == []
    _assert_restored(root)


@pytest.mark.parametrize(
    "os_name, shell, launcher",
    [
        ("nt", "cmd", "coordinator-relaunch.cmd"),
        ("posix", "sh", "coordinator-relaunch.sh"),
    ],
)
def test_the_launcher_runs_detached_in_the_repo_root(
    tmp_path, os_name, shell, launcher
):
    """Implements: TC-318"""
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / launcher).write_text("", encoding="utf-8")
    seen = []
    guard.launch_detached(
        tmp_path,
        tmp_path / "p.txt",
        "tok",
        popen=lambda argv, **kw: seen.append((argv, kw)) or Process(None),
        os_name=os_name,
        grace=0,
    )
    ((argv, kw),) = seen
    if os_name == "nt":
        assert argv == 'cmd /d /s /c ""{}" "{}" "{}" "tok""'.format(
            tmp_path / "scripts" / launcher, tmp_path, tmp_path / "p.txt"
        )
    else:
        assert argv == [
            shell,
            str(tmp_path / "scripts" / launcher),
            str(tmp_path),
            str(tmp_path / "p.txt"),
            "tok",
        ]
    assert kw["cwd"] == str(tmp_path)
    handles = {"stdin", "stdout", "stderr"}
    if os_name == "nt":  # the new console's own handles stay the successor's
        assert kw["creationflags"] and not handles & set(kw)
    else:
        assert kw["start_new_session"] and handles <= set(kw)
    for code, launched in ((0, True), (42, False)):
        try:
            guard.launch_detached(
                tmp_path,
                tmp_path / "p.txt",
                "t",
                popen=lambda argv, **kw: Process(code),
                os_name=os_name,
                grace=0,
            )
            assert launched
        except OSError as exc:
            assert not launched and "exited 42" in str(exc)
    with pytest.raises(OSError):
        guard.launch_detached(
            tmp_path / "none", tmp_path / "p.txt", "t", popen=None, os_name=os_name
        )


def test_exec_claude_passes_the_prompt_as_one_argument(tmp_path):
    """Implements: TC-318"""
    prompt = tmp_path / "p.txt"
    prompt.write_text('line one "quoted" & more\nline two %PATH%', encoding="utf-8")
    seen = []
    guard.exec_claude(prompt, run=lambda argv: seen.append(argv) or 0)
    assert seen == [["claude", 'line one "quoted" & more\nline two %PATH%']]


def test_the_prompt_file_step_exits_with_the_agent_tools_own_code(
    tmp_path, monkeypatch
):
    """The Windows launcher's last step, run from the guard's command line,
    exits with the agent command-line tool's own exit code, so a tool that
    fails at once fails the launch within its grace period.

    Implements: TC-318
    """
    prompt = tmp_path / "p.txt"
    prompt.write_text("Resume.", encoding="utf-8")
    seen = []
    codes = iter([7, 7, 0])

    def run(argv):
        seen.append(argv)
        return next(codes)

    assert guard.exec_claude(prompt, run=run) == 7
    monkeypatch.setattr(guard.exec_claude, "__defaults__", (run,))
    assert guard.main(["exec-claude", "--prompt-file", str(prompt)]) == 7
    assert guard.main(["exec-claude", "--prompt-file", str(prompt)]) == 0
    assert seen == [["claude", "Resume."]] * 3


# --- registration and the dry run -------------------------------------------------------


def test_the_guard_hooks_are_this_repos_opt_in_not_its_tracked_settings():
    """Operator ruling 2026-10-10 (WI-880): the committed project settings carry
    no guard hook, so a machine runs the guard only after the machine-local
    opt-in; the inert example that opt-in reads registers the guard on every
    event it serves, at this repository's own script path.

    Implements: TC-345
    """
    from kitlib import guard_hooks

    tracked = json.loads((ROOT / ".claude" / "settings.json").read_text("utf-8"))
    assert guard_hooks.guard_groups(tracked) == {}
    example = ROOT / ".claude" / "settings.json.example"
    found = guard_hooks.guard_groups(json.loads(example.read_text("utf-8")))
    wanted = {
        "PreToolUse",
        "PostToolUse",
        "PostToolUseFailure",
        "UserPromptSubmit",
        "Stop",
        "SessionStart",
        "SessionEnd",
        "PreCompact",
    }
    assert set(found) == wanted
    for name in wanted:
        (group,) = found[name]
        (entry,) = group["hooks"]
        assert entry["type"] == "command"
        assert entry["command"].endswith(
            'project-trajectory/scripts/coordinator_guard.py" hook'
        )


# --- the guard hooks' four-state reading ------------------------------------------

KIT_EXAMPLE = SCRIPTS.parent / "agent-hooks" / "claude.settings.json"
USER_AUDIT = {"type": "command", "command": "echo user-audit-notification"}


def _hooks_lib():
    from kitlib import guard_hooks

    return guard_hooks


def _example():
    return json.loads(KIT_EXAMPLE.read_text("utf-8"))


def _installed(interpreter=None, **changes):
    """Settings holding the example's guard groups (bound when `interpreter`
    is given), with `changes` applied per event: a callable edits that
    event's group list in place, None deletes the event."""
    lib = _hooks_lib()
    groups = json.loads(json.dumps(lib.guard_groups(_example())))
    if interpreter:
        groups = {e: [lib.bind(g, interpreter) for g in gs] for e, gs in groups.items()}
    for event, change in changes.items():
        if change is None:
            del groups[event]
        else:
            change(groups[event])
    return {"permissions": {"allow": ["Bash(git status)"]}, "hooks": groups}


def _guard_matcher(example_path):
    """The matcher of the guard's one PreToolUse group in `example_path`,
    after asserting that no other guard group carries one."""
    found = _hooks_lib().guard_groups(json.loads(example_path.read_text("utf-8")))
    (pre,) = found["PreToolUse"]
    for event, groups in found.items():
        for group in groups:
            if group is not pre:
                assert "matcher" not in group, (event, group)
    return pre.get("matcher")


@pytest.mark.parametrize(
    "example_path",
    [KIT_EXAMPLE, ROOT / ".claude" / "settings.json.example"],
    ids=["kit", "this-repo"],
)
def test_the_pre_tool_use_matcher_names_exactly_the_launch_and_shell_tools(
    example_path,
):
    """The guard runs before a call only for the tools it can deny: the
    matcher's alternatives are exactly the two tool tables' keys, so a tool
    added to either cannot be left unmatched. PostToolUse, PostToolUseFailure
    and every other guard group stay unmatched.

    Implements: TC-345
    """
    matcher = _guard_matcher(example_path)
    assert matcher, "the guard's PreToolUse group carries no matcher"
    names = matcher.split("|")
    assert all(re.fullmatch(r"[A-Za-z]+", n) for n in names), names
    assert len(names) == len(set(names)), names
    assert set(names) == set(guard.LAUNCH_TOOLS) | set(guard.SHELL_TOOLS)


NO_FILE = object()  # READINGS' settings when there is no file: the reader's ABSENT


def _beside_the_guard(groups):
    groups[0]["hooks"].insert(0, dict(USER_AUDIT))


def _a_second_group(groups):
    groups.append({"hooks": [dict(USER_AUDIT)]})


def _a_matcher(groups):
    groups[0]["matcher"] = "Bash"


READINGS = {
    "no guard group": (
        {"hooks": {"Stop": [{"hooks": [USER_AUDIT]}]}},
        None,
        "none",
        (),
    ),
    "absent file": (None, NO_FILE, "absent", ()),
    "empty object": (None, {}, "absent", ()),
    "permissions only": (None, {"permissions": {"allow": []}}, "absent", ()),
    "events as []": (
        None,
        {"hooks": {"Stop": [], "PreToolUse": [], "Notification": [{"hooks": []}]}},
        "absent",
        (),
    ),
    "bare python": (None, _installed(), "on", ()),
    "bound path": (None, _installed("C:/x/python.exe"), "on", ()),
    "changed matcher": (None, _installed(PreToolUse=_a_matcher), "on", ()),
    "mixed PreToolUse group": (
        None,
        _installed(PreToolUse=_beside_the_guard),
        "occupied",
        ("PreToolUse", "echo user-audit-notification"),
    ),
    "two groups on Stop": (
        None,
        _installed(Stop=_a_second_group),
        "occupied",
        ("Stop", "2 hook groups", "echo user-audit-notification"),
    ),
    "SessionEnd missing": (
        None,
        _installed(SessionEnd=None),
        "occupied",
        ("SessionEnd", "missing"),
    ),
    "unparseable": (
        None,
        "Expecting value: line 1 column 1 (char 0)",
        "occupied",
        ("Expecting value",),
    ),
    "zero-byte file": (None, "", "occupied", ("does not parse",)),
    "not an object": (None, [], "occupied", ("not a JSON object",)),
    "a null document": (None, None, "occupied", ("not a JSON object",)),
    "a null event": (
        None,
        {"hooks": {"PreToolUse": None}},
        "occupied",
        ("PreToolUse", "not a list"),
    ),
    "hooks a list": (None, {"hooks": []}, "occupied", ("`hooks`",)),
    "an event a dict": (None, {"hooks": {"Stop": {}}}, "occupied", ("Stop",)),
    "a group without hooks": (
        None,
        {"hooks": {"PreCompact": [{"matcher": "x"}]}},
        "occupied",
        ("PreCompact", "no `hooks` list"),
    ),
    "a command 7": (
        None,
        {"hooks": {"SessionStart": [{"hooks": [{"command": 7}]}]}},
        "occupied",
        ("SessionStart", "not a string"),
    ),
    "unreadable example": (
        "PermissionError: denied",
        None,
        "occupied",
        ("example", "PermissionError: denied"),
    ),
}


def _read(lib, case):
    """`READINGS[case]` read: a string example or settings is a `Problem`
    with that text ("" a zero-byte file's parse failure), and `NO_FILE` is
    the reader's own value for no file; None is a parsed JSON null."""
    example, settings, _, _ = READINGS[case]
    example = _example() if example is None else example
    if isinstance(example, str):
        example = lib.Problem(example)
    if settings is NO_FILE:
        settings = lib.ABSENT
    elif isinstance(settings, str):
        settings = lib.Problem(settings or "the file does not parse: it is empty")
    return lib.read_state(example, settings)


@pytest.mark.parametrize("case", list(READINGS))
def test_the_hooks_reading_is_none_absent_on_or_occupied(case):
    """The guard events are the example's; each holds nothing, exactly the
    guard's own command by name, or something else (named).

    Implements: TC-345
    """
    lib = _hooks_lib()
    _, _, word, named = READINGS[case]
    reading = _read(lib, case)
    text = "\n".join(reading.problems)
    assert (reading.word, bool(text)) == (word, word == "occupied")
    assert all(part in text for part in named), text
    if word == "occupied":
        refusal = lib.refusal_text(Path("x/.claude/settings.local.json"), reading)
        assert "settings.local.json" in refusal
        assert all(problem in refusal for problem in reading.problems)
        assert "move those hooks to another settings file" in refusal
        assert "remove them, then run again" in refusal


def test_a_user_command_ending_in_the_guards_name_reads_as_the_guards():
    """The stated residue: a command whose last words are the guard's file
    name and `hook` is read as the guard's, whatever comes before; a command
    that only names the guard's file, or ends otherwise, is not.

    Implements: TC-345
    """
    lib = _hooks_lib()
    assert lib.is_guard_command('python "${X}/scripts/coordinator_guard.py" hook')
    assert lib.is_guard_command(
        '"C:/a b/python.exe" "C:/a b/coordinator_guard.py" hook'
    )
    assert lib.is_guard_command(r"py C:\kit\scripts\coordinator_guard.py hook")
    assert lib.is_guard_command(
        "sh -c 'echo hi' && python my/coordinator_guard.py hook"
    )
    assert not lib.is_guard_command("ruff check scripts/coordinator_guard.py")
    assert not lib.is_guard_command("python coordinator_guard.py hook --dry")
    assert not lib.is_guard_command("coordinator_guard.py hook")
    assert not lib.is_guard_command("python other_guard.py hook")
    assert not lib.is_guard_command(7)


# --- the take reads the guard hooks first ------------------------------------------


def _with_example(root):
    """`root` given the kit's inert example; returns its machine-local
    settings path (absent until written)."""
    example = root / ".claude" / "settings.json.example"
    example.parent.mkdir(parents=True, exist_ok=True)
    example.write_bytes(KIT_EXAMPLE.read_bytes())
    return root / ".claude" / "settings.local.json"


def _no_holder(root):
    directory = guard.lease_dir(root)
    assert guard._load(directory) == {}
    assert not (directory / "events.jsonl").exists()


def test_with_the_hooks_absent_and_no_terminal_the_take_refuses_naming_dev_setup(root):
    """Implements: TC-345"""
    local = _with_example(root)
    refusal = guard.take(root, COORD, ask=None)
    assert isinstance(refusal, str)
    for part in ("dev-setup", "the bare `run`", "answer yes", "settings.local.json"):
        assert part in refusal, refusal
    _no_holder(root)
    assert not local.exists()


@pytest.mark.parametrize("state", ["on", "none"])
def test_the_take_goes_on_at_on_and_at_none(root, state):
    """Implements: TC-345"""
    if state == "on":
        local = _with_example(root)
        lib = _hooks_lib()
        assert (
            lib.install_hooks(root, local.with_name("settings.json.example")).word
            == "on"
        )
    assert guard.take(root, COORD, ask=_never_asked) is None
    assert guard._load(guard.lease_dir(root))["holder"] == COORD


def _never_asked(prompt):
    raise AssertionError("asked: " + prompt)


def test_an_occupied_slot_refuses_the_take(root):
    """Implements: TC-345"""
    local = _with_example(root)
    local.write_text(json.dumps(_installed(PreToolUse=_beside_the_guard)), "utf-8")
    before = local.read_bytes()
    refusal = guard.take(root, COORD, ask=_never_asked)
    assert isinstance(refusal, str)
    for part in ("settings.local.json", "PreToolUse", "echo user-audit-notification"):
        assert part in refusal, refusal
    _no_holder(root)
    assert local.read_bytes() == before


@pytest.mark.parametrize(
    "text, named",
    [
        ("null", ("not a JSON object",)),
        ('{"hooks": {"PreToolUse": null}}', ("PreToolUse", "not a list")),
    ],
)
def test_a_json_null_in_the_settings_refuses_the_take_and_is_never_asked(
    root, text, named
):
    """A null document, or a null guard event, is a malformed file, not an
    absent one: the take refuses naming it, asks nothing, records no holder,
    and leaves the file byte for byte."""
    local = _with_example(root)
    local.write_text(text, "utf-8")
    before = local.read_bytes()
    refusal = guard.take(root, COORD, ask=_never_asked)
    assert isinstance(refusal, str)
    assert "settings.local.json" in refusal, refusal
    assert all(part in refusal for part in named), refusal
    _no_holder(root)
    assert local.read_bytes() == before


@pytest.mark.parametrize("answer", ["y", "n"])
def test_at_a_terminal_the_take_asks_installs_and_takes_after_a_yes_and_refuses_after_a_no(
    root, capsys, answer
):
    """Implements: TC-345"""
    local = _with_example(root)
    asked = []

    def ask(prompt):
        asked.append(prompt)
        return answer

    result = guard.take(root, COORD, ask=ask)
    assert len(asked) == 1 and "Write the coordinator's" in asked[0]
    if answer == "y":
        assert result is None
        assert guard._load(guard.lease_dir(root))["holder"] == COORD
        example = local.with_name("settings.json.example")
        assert _hooks_lib().hooks_state(root, example).word == "on"
        assert "sessions started from now on" in capsys.readouterr().out
    else:
        assert isinstance(result, str) and "answer yes" in result, result
        _no_holder(root)
        assert not local.exists()


def _raises_disk_full(path, text):
    raise OSError("disk full")


def _writes_a_partial_file(path, text):
    Path(path).write_text("{", encoding="utf-8")


@pytest.mark.parametrize(
    "write, named",
    [(_raises_disk_full, "disk full"), (_writes_a_partial_file, "does not parse")],
)
def test_a_consented_install_whose_write_fails_refuses_the_take(
    root, monkeypatch, write, named
):
    """Implements: TC-345"""
    _with_example(root)
    monkeypatch.setattr(_hooks_lib(), "write_atomic", write)
    refusal = guard.take(root, COORD, ask=lambda prompt: "y")
    assert isinstance(refusal, str)
    assert "settings.local.json" in refusal and named in refusal, refusal
    assert "move or repair that file, then run again" in refusal, refusal
    _no_holder(root)


def test_a_failed_offer_names_the_file_the_error_and_the_fix(root, monkeypatch, capsys):
    """`hooks --offer` after a yes whose write fails exits 1 with the file,
    the error and the fix on stderr, the text every dev-setup offer prints
    on its `[missing]` line.

    Implements: TC-345
    """
    local = _with_example(root)
    monkeypatch.setattr(_hooks_lib(), "write_atomic", _raises_disk_full)
    monkeypatch.setattr(guard, "_terminal_ask", lambda: lambda prompt: "y")
    example = local.with_name("settings.json.example")
    argv = ["--root", str(root), "hooks", "--example", str(example), "--offer"]
    assert guard.main(argv) == 1
    err = capsys.readouterr().err
    for part in ("settings.local.json", "disk full", "move or repair that file"):
        assert part in err, err
    assert not local.exists()


def test_a_stdin_on_the_null_device_is_no_terminal(monkeypatch):
    """The null device is a character device, which Windows `isatty` reads as
    a terminal; an agent's shell tool hands it to a child. Nobody can be
    asked there.

    Implements: TC-345
    """
    monkeypatch.delenv("CI", raising=False)
    with open(os.devnull, encoding="utf-8") as null:
        monkeypatch.setattr(sys, "stdin", null)
        assert guard._terminal_ask() is None


def test_guard_hooks_holds_no_merge_or_ownership_code():
    """The slot is never shared, so nothing merges beside another hook and
    nothing owns commands inside a shared group; nothing re-enables.

    Implements: TC-345
    """
    lib = _hooks_lib()
    for name in ("merged", "command_shapes", "_owns", "_without_guard"):
        assert not hasattr(lib, name), name
    for name in ("enable_hooks", "_guard_plan"):
        assert not hasattr(guard, name), name


def test_end_to_end_dry_run(root, tx, tmp_path, monkeypatch):
    """Over the threshold: the latch, the instruction and a refused claim;
    then a stubbed exit launches exactly once, and the successor takes over.

    Implements: TC-318
    """
    held(root, tx)
    tx.reply(700)
    out = guard.hook(ev("PreToolUse", transcript=tx.path), root, env={})
    assert "Close out now" in out["hookSpecificOutput"]["additionalContext"]
    monkeypatch.setenv(guard.SESSION_ENV, COORD)
    assert integ.claim(root, "WI-001", "wi-001") == 1
    handoff = tmp_path / "handoff.md"
    handoff.write_text(HANDOFF, encoding="utf-8")
    assert guard.request_relaunch(root, handoff, COORD) is None
    launch = Launches()
    for _ in range(2):
        guard.hook(
            ev("SessionEnd", reason="prompt_input_exit"), root, env={}, launch=launch
        )
    assert len(launch.calls) == 1
    token = launch.calls[0][2]
    guard.hook(
        ev("SessionStart", session=OTHER, transcript="n.jsonl"),
        root,
        env={guard.TAKE_ENV: token},
    )
    assert guard._load(guard.lease_dir(root))["holder"] == OTHER


def test_a_session_the_command_is_given_wins_over_the_variable(
    root, tx, tmp_path, monkeypatch
):
    """Implements: TC-533"""
    # WI-1025: the agent tool's environment body, its clause moved to LLR-423.
    # The variable names another session; the command line names the holder.
    held(root, tx)
    handoff = str(_handoff(tmp_path))
    argv = ["--root", str(root), "handback", "--handoff", handoff]
    monkeypatch.setenv(guard.SESSION_ENV, OTHER)
    assert guard.main(argv) == 1  # the variable alone names a non-holder
    assert guard.main(argv + ["--session", COORD]) == 0  # the given session wins
