"""The session service's record step on real lanes, and the retired paths'
whole-kit walk.

Split verbatim out of `test_session_service.py` (WI-1039): the `record` cases
here each build a claimed lane (a real git repository with a linked worktree,
`conftest.claimed_lane`) so the log is committed, or not, as the lane decides,
and one case parses every kit script's syntax tree once per retired name. They
are in `tests/conftest.py` `SLOW_MODULES` and run at slice/phase close and in
CI. Their in-process pin is `test_session_service.py` (`act` and `record` in
memory with an injected runner, the usage record, the spool and the
structural guards), whose runners and fixtures this module imports.

Implements: TC-265
"""

import ast
import json
from pathlib import Path

import pytest
from conftest import claimed_lane
from test_session_service import (
    PINNED,
    _act,
    _call_logs,
    _capture,
    _failing_ls_tree,
    _fixture,
    _kit_sources,
    _plain_call,
    _runner,
    _spool,
    common,
    svc,
)


def test_call_records_one_log_with_the_usage_record_and_the_raw_stream(
    tmp_path, monkeypatch
):
    root = claimed_lane(tmp_path)  # a claimed lane commits its log (WI-960)
    committed = []
    monkeypatch.setattr(svc.agent_common, "commit_telemetry", _capture(committed))
    stream = _fixture("claude-stream-json.jsonl")
    call = svc.Call(
        root=root,
        role="PROBE",
        template="claude -p --model {model}",
        model="sonnet",
        prompt="Reply OK",
        source_event="recovery-probe",
        runner=_runner(stream),
    )
    out = svc.call(call)
    logs = list((root / "docs" / "iteration").glob("call_*.log"))
    assert len(logs) == 1 and len(committed) == 1
    row = common.read_log_meta(logs[0])
    assert row["outcome"] == "COMPLETED" and row["phase"] == "PROBE"
    assert row["cli"] == "claude"
    assert row["semconv"].endswith(PINNED)
    assert row["gen_ai.usage.input_tokens"] == str(4 + 48084 + 48265)
    assert row["gen_ai.response.model"] == "claude-sonnet-5"
    assert row["context-used"] == "48267" and int(row["context-pct"]) <= 100
    assert row["invocation-id"] == out.metrics["invocation-id"]
    # The transcript is the raw stream, not a reduced result.
    assert '"type":"assistant"' in logs[0].read_text(encoding="utf-8")


def test_a_ctrl_c_in_an_attached_sitting_persists_a_complete_record(
    tmp_path, monkeypatch
):
    root = claimed_lane(tmp_path)  # a claimed lane commits its log (WI-960)
    committed = []
    monkeypatch.setattr(svc.agent_common, "commit_telemetry", _capture(committed))

    def interrupted(*a, **k):
        raise KeyboardInterrupt

    call = svc.Call(
        root=root,
        role="INTERACTIVE",
        template="agent",
        model="m",
        attached=True,
        runner=interrupted,
    )
    with pytest.raises(KeyboardInterrupt):
        svc.call(call)
    logs = list((root / "docs" / "iteration").glob("call_*.log"))
    assert len(logs) == 1 and committed
    header = logs[0].read_text(encoding="utf-8")
    assert "# outcome: INTERRUPTED" in header
    assert "# usage-status: unavailable" in header
    assert "# wall-secs: \n" not in header and "# ended-at: \n" not in header


def test_call_runs_the_callers_seam_between_act_and_record(tmp_path, monkeypatch):
    """`call(between=..., report=...)`: the caller's seam runs after `act`
    and before the log is written, given the Outcome (None when the launch
    raised), and the record's report is filled for the caller; an
    interrupted call still runs the seam and is recorded INTERRUPTED.
    Adequacy witness: a seam run after the record, or skipped when the
    launch raised, sees a log or no call here.

    Implements: TC-384
    """
    lane = claimed_lane(tmp_path)
    committed = []
    monkeypatch.setattr(svc.agent_common, "commit_telemetry", _capture(committed))
    iter_dir = lane / "docs" / "iteration"
    seen = []

    def between(outcome):
        seen.append((outcome, _call_logs(iter_dir)))

    report = {}
    out = svc.call(_plain_call(lane), between=between, report=report)
    assert len(seen) == 1 and seen[0][0] is out and seen[0][1] == []
    assert report["committed"] and report["path"] in _call_logs(iter_dir)

    def interrupted(*_args, **_kwargs):
        raise KeyboardInterrupt

    seen.clear()
    report = {}
    call = svc.Call(
        root=lane, role="CRITIQUE", template="agent", model="m", runner=interrupted
    )
    with pytest.raises(KeyboardInterrupt):
        svc.call(call, between=between, report=report)
    assert len(seen) == 1 and seen[0][0] is None
    header = Path(report["path"]).read_text(encoding="utf-8")
    assert "# outcome: INTERRUPTED" in header
    assert len(committed) == 2


def test_provider_metadata_cannot_inject_log_headers(tmp_path, monkeypatch):
    root = claimed_lane(tmp_path)  # a claimed lane commits its log (WI-960)
    monkeypatch.setattr(svc.agent_common, "commit_telemetry", _capture([]))
    payload = "provider\n# outcome: COMPLETED"
    stream = json.dumps({"type": "result", "session_id": payload, "model": payload})
    call = svc.Call(
        root=root, role="BUILD", template="agent", runner=_runner(stream, code=1)
    )
    svc.call(call)
    (log,) = (root / "docs" / "iteration").glob("call_*.log")
    row = common.read_log_meta(log)
    assert row["outcome"] == "ERROR"
    assert row["session-id"] == payload.replace("\n", "\\n")


def test_the_worker_record_takes_the_callers_row_and_the_raw_stream_file(
    tmp_path, monkeypatch
):
    root = claimed_lane(tmp_path)  # a claimed lane commits its log (WI-960)
    committed = []
    monkeypatch.setattr(svc.agent_common, "commit_telemetry", _capture(committed))
    out = _act(root, "agent", json.dumps({"type": "result", "result": "ok"}))
    meta = {"session": "007", "stamp": "s", "outcome": "COMPLETED", "phase": "BUILD"}
    path = svc.record(
        out,
        meta,
        iter_dir=root / "logs",
        raw_dir=root / "raw",
        raw_name="007-s.log",
        label="BUILD COMPLETED",
        session="t007",
    )
    assert path.parent == root / "logs"
    assert (root / "raw" / "007-s.log").read_text(encoding="utf-8") == out.stream
    row = common.read_log_meta(path)
    assert row["session"] == "007" and row["invocation-id"]
    assert committed[0][1:3] == ("t007", "BUILD COMPLETED")


@pytest.mark.parametrize("reader", ["worktree-records", "ls-tree"])
def test_an_unreadable_lane_reading_spools(tmp_path, monkeypatch, reader):
    """A claimed lane whose worktree records cannot be read is treated as
    not a lane; when its claim reads (the branch's tree and trunk's, both
    through `agent_common.git`'s `ls-tree`) both fail, each adds no claim, so
    neither readable tree shows it claimed and it is not a lane either: the
    direction that never writes to trunk.

    Implements: TC-384
    """
    lane = claimed_lane(tmp_path)
    committed = []
    monkeypatch.setattr(svc.agent_common, "commit_telemetry", _capture(committed))
    if reader == "worktree-records":
        monkeypatch.setattr(svc.agent_common, "worktree_records", lambda root: [])
    else:
        _failing_ls_tree(monkeypatch)
    svc.call(_plain_call(lane))
    assert _call_logs(lane / "docs" / "iteration") == []
    assert len(_call_logs(_spool(lane))) == 1
    assert committed == []


def test_a_refused_telemetry_commit_is_reported_to_the_caller(tmp_path, monkeypatch):
    """In a lane, `record` keeps `commit_telemetry`'s refusal text and hands
    it to its caller; a commit that lands reports none.

    Implements: TC-384
    """
    lane = claimed_lane(tmp_path)
    veto = "telemetry commit refused: the pre-commit hook vetoed it"
    answers = [veto, None]
    monkeypatch.setattr(
        svc.agent_common, "commit_telemetry", lambda *a, **k: answers.pop(0)
    )
    reports = []
    for _ in range(2):
        out = svc.act(_plain_call(lane))
        report = {}
        path = svc.record(out, svc._call_row(out.metrics, "COMPLETED"), report=report)
        reports.append((path, report))
    (refused_path, refused), (kept_path, kept) = reports
    assert refused == {
        "path": refused_path,
        "spooled": False,
        "committed": False,
        "refusal": veto,
    }
    assert kept == {
        "path": kept_path,
        "spooled": False,
        "committed": True,
        "refusal": "",
    }
    assert refused_path.parent == lane / "docs" / "iteration"


def test_the_retired_launch_and_logging_paths_are_gone():
    for name in (
        "invoke_and_persist",
        "invoke_session",
        "_run_attached_session",
        "family_context_telemetry",
        "_result_accounting",
        "write_raw_stream",
    ):
        users = {
            path
            for path, text in _kit_sources()
            if any(
                getattr(n, "id", getattr(n, "attr", None)) == name
                for n in ast.walk(ast.parse(text))
            )
        }
        assert users == set(), name


def test_a_credential_in_a_raw_usage_line_is_redacted_in_the_log_header(
    tmp_path, monkeypatch
):
    """Implements: TC-172"""
    root = claimed_lane(tmp_path)  # a claimed lane commits its log (WI-960)
    # The claude usage line is its result event, which carries the result
    # text; the header is committed history, so it passes the same redaction
    # seam the transcript does.
    monkeypatch.setattr(svc.agent_common, "commit_telemetry", _capture([]))
    key = "sk-ant-api03-" + "A" * 30
    stream = json.dumps(
        {"type": "result", "result": "leaked " + key, "usage": {"input_tokens": 1}}
    )
    call = svc.Call(
        root=root,
        role="BUILD",
        template="claude -p",
        runner=_runner(stream),
    )
    svc.call(call)
    (log,) = (root / "docs" / "iteration").glob("call_*.log")
    text = log.read_text(encoding="utf-8")
    assert key not in text
    header = text.split("# ---")[0]
    assert "[REDACTED]" in header and "# raw-usage: [" in header
