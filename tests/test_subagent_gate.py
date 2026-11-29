"""TC-043 — the subagent spawn gate (SR-043 / LLR-040).

The gate is a Claude PreToolUse hook: OPT-IN, FAIL-OPEN fan-out supervision for
unattended runs, with the override held by the launcher (not the model), and
fail-open so a broken gate never wedges the agent's tools. Exercised two ways:
the pure `decide()` core directly, and `main()` end-to-end as the real hook
(JSON on stdin -> permissionDecision on stdout + exit code).

ABSENCE AND CORRUPTION ARE TESTED SEPARATELY (repo review 2026-08-19, M-13).
Only one of them is a policy: an absent dial means nobody asked for the gate
(`allow`), while a corrupt one means somebody did and the file broke -- and
since OI-46 ruled (1a) (2026-08-20, WI-491) those two routes no longer land on
the same decision either: a present-but-unparseable process.toml now asks
(fail-closed), aligned with the twin readers in check_trajectory.py /
gen_okf.py. Covering them with a single assertion is what let this module's
header claim "deny-by-default" for as long as it did -- nothing forced a
reader to look at what the failure paths actually do.

Implements: TC-043
"""

import json
import subprocess
import sys

from conftest import SCRIPTS, load_script

gate = load_script("subagent_gate")


# --- pure decision core -------------------------------------------------------


def test_deny_policy_refuses_a_spawn():
    assert gate.decide("Task", "deny", "")[0] == "deny"
    assert gate.decide("Agent", "deny", "")[0] == "deny"


def test_ask_policy_defers_to_acceptance():
    assert gate.decide("Task", "ask", "")[0] == "ask"


def test_off_and_absent_allow():
    assert gate.decide("Task", "off", "")[0] == "allow"
    assert gate.decide("Task", "", "")[0] == "allow"  # absent policy file


def test_launcher_override_beats_deny():
    # The operator-set env override wins even under the strictest policy.
    assert gate.decide("Task", "deny", "allow")[0] == "allow"


def test_non_spawn_tool_is_never_gated():
    assert gate.decide("Read", "deny", "")[0] == "defer"
    assert gate.decide("Bash", "deny", "")[0] == "defer"


def test_unrecognized_policy_asks_never_harder_than_deny():
    assert gate.decide("Task", "banana", "")[0] == "ask"


# --- main() as the real hook --------------------------------------------------


def run_hook(payload, cwd, env_extra=None):
    """Invoke the gate as Claude would: JSON on stdin, read stdout + exit code."""
    import os

    env = dict(os.environ)
    env["CLAUDE_PROJECT_DIR"] = str(cwd)
    if env_extra:
        env.update(env_extra)
    proc = subprocess.run(
        [sys.executable, str(SCRIPTS / "subagent_gate.py")],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        cwd=str(cwd),
        env=env,
    )
    return proc


def _write_policy(root, value):
    (root / "docs").mkdir(exist_ok=True)
    (root / "docs" / "subagent-gate").write_text(value + "\n", encoding="utf-8")


def test_hook_denies_and_exits_2(tmp_path):
    _write_policy(tmp_path, "deny")
    proc = run_hook({"tool_name": "Task"}, tmp_path)
    assert proc.returncode == 2
    out = json.loads(proc.stdout)
    assert out["hookSpecificOutput"]["permissionDecision"] == "deny"
    # the paper trail recorded the decision
    log = (tmp_path / "out" / "subagent-gate.log").read_text(encoding="utf-8")
    assert "Task\tdeny" in log


def test_hook_allows_when_off(tmp_path):
    _write_policy(tmp_path, "off")
    proc = run_hook({"tool_name": "Task"}, tmp_path)
    assert proc.returncode == 0
    assert (
        json.loads(proc.stdout)["hookSpecificOutput"]["permissionDecision"] == "allow"
    )


def test_hook_override_allows_under_deny(tmp_path):
    _write_policy(tmp_path, "deny")
    proc = run_hook({"tool_name": "Task"}, tmp_path, {"SUBAGENT_GATE": "allow"})
    assert proc.returncode == 0
    assert (
        json.loads(proc.stdout)["hookSpecificOutput"]["permissionDecision"] == "allow"
    )


def test_hook_defers_non_spawn_tool_silently(tmp_path):
    _write_policy(tmp_path, "deny")
    proc = run_hook({"tool_name": "Read"}, tmp_path)
    assert proc.returncode == 0
    assert proc.stdout.strip() == ""  # defer: no output, proceed normally
    # ...and no decision line: the log records every decision but a defer.
    assert not (tmp_path / "out" / "subagent-gate.log").exists()


def test_hook_fails_open_on_malformed_payload(tmp_path):
    _write_policy(tmp_path, "deny")
    # Not JSON at all — the gate must allow (exit 0) and log the failure, never
    # wedge the tool on a broken payload.
    proc = subprocess.run(
        [sys.executable, str(SCRIPTS / "subagent_gate.py")],
        input="this is not json",
        capture_output=True,
        text=True,
        cwd=str(tmp_path),
        env={**_env_with_root(tmp_path)},
    )
    assert proc.returncode == 0
    log = (tmp_path / "out" / "subagent-gate.log").read_text(encoding="utf-8")
    assert "failing open" in log


def _env_with_root(root):
    import os

    env = dict(os.environ)
    env["CLAUDE_PROJECT_DIR"] = str(root)
    return env


# --- absence vs corruption: the same `allow`, two different reasons -----------
#
# M-13's remaining half. `test_off_and_absent_allow` above covers the DECLARED
# `off` and the pure-absence route through `decide()`. These pin the policy
# READER's failure paths, which nothing exercised: a broken `process.toml` is
# not the same event as no `process.toml`, and the module documents a
# deliberate divergence from its twins about it.


def _write_process_toml(root, body):
    (root / "docs").mkdir(exist_ok=True)
    (root / "docs" / "process.toml").write_text(body, encoding="utf-8")


def test_absent_process_toml_reads_as_undeclared(tmp_path):
    # Nobody asked for the gate. None means "this file has nothing to say",
    # which is what sends main() on to the legacy one-word fallback.
    assert gate.read_process_policy(tmp_path) is None


def test_corrupt_process_toml_reads_unparseable_not_undeclared(tmp_path):
    # Somebody asked and the file broke. OI-46 ruled (1a), 2026-08-20 (WI-491):
    # this module now aligns with the twins in check_trajectory.py / gen_okf.py,
    # which read an unparseable process.toml as ON (loud) rather than
    # undeclared (quiet). Here "loud" is the UNPARSEABLE sentinel, which
    # decide() resolves to `ask` -- distinct from the plain `None` an absent
    # file returns, so main() does not fall through to the legacy file.
    _write_process_toml(tmp_path, "[checks\nsubagent_gate = ")
    assert gate.read_process_policy(tmp_path) is gate.UNPARSEABLE
    assert gate.decide("Task", gate.UNPARSEABLE, "")[0] == "ask"


def test_corruption_keeps_an_explicit_legacy_deny(tmp_path):
    # THE REGRESSION THE 2026-08-21 REVIEW MEASURED (C-2), and the reason this
    # test says the opposite of what WI-491 first wrote here. OI-46 (1a) closed
    # the fall-through so a corrupt process.toml could not read as a quiet
    # `off`; the first cut closed it by SHORT-CIRCUITING to `ask`, which in
    # this exact fixture -- both surfaces live, the supported mid-migration
    # state `bootstrap.py --migrate-config` serves -- turned an operator's
    # explicit `deny` (exit 2, the run halts) into `ask` at exit 0. Under a
    # non-interactive harness where `ask` degrades to proceed, the spawn
    # happens. A fail-closed arm takes the MORE RESTRICTIVE of the two; it
    # never loosens a decision the operator already wrote down.
    _write_process_toml(tmp_path, "this is not toml {{{")
    _write_policy(tmp_path, "deny")
    proc = run_hook({"tool_name": "Task"}, tmp_path)
    assert proc.returncode == 2
    out = json.loads(proc.stdout)
    assert out["hookSpecificOutput"]["permissionDecision"] == "deny"


def test_corruption_with_no_legacy_file_asks(tmp_path):
    # The other half of the same arm, kept BESIDE it so the pair reads as one
    # rule: with nothing more restrictive declared anywhere, a corrupt
    # process.toml still asks rather than allowing -- which is the closing
    # direction OI-46 (1a) ruled and the only claim WI-491's subject was
    # entitled to make.
    _write_process_toml(tmp_path, "this is not toml {{{")
    proc = run_hook({"tool_name": "Task"}, tmp_path)
    assert proc.returncode == 0
    out = json.loads(proc.stdout)
    assert out["hookSpecificOutput"]["permissionDecision"] == "ask"


def test_corruption_does_not_let_a_legacy_off_reopen_the_gate(tmp_path):
    # And the direction the fall-through USED to fail in: a legacy `off` is
    # LESS restrictive than `ask`, so it loses. The legacy file is a floor on
    # this arm, never the policy.
    _write_process_toml(tmp_path, "this is not toml {{{")
    _write_policy(tmp_path, "off")
    proc = run_hook({"tool_name": "Task"}, tmp_path)
    assert proc.returncode == 0
    out = json.loads(proc.stdout)
    assert out["hookSpecificOutput"]["permissionDecision"] == "ask"


def test_garbled_policy_value_asks_and_is_never_a_quiet_off(tmp_path):
    # A non-string dial is RENDERED rather than dropped, so it reaches
    # `decide()`'s unrecognized arm and asks. The failure this forbids is the
    # quiet one: a garbled value on a fan-out guardrail reading as `off`.
    _write_process_toml(tmp_path, "[checks]\nsubagent_gate = 42\n")
    assert gate.read_process_policy(tmp_path) == "42"
    proc = run_hook({"tool_name": "Task"}, tmp_path)
    assert proc.returncode == 0
    out = json.loads(proc.stdout)
    assert out["hookSpecificOutput"]["permissionDecision"] == "ask"


# --- WI-1025: the gate bodies' clauses, moved to LLR-040 ----------------------


def _raw_hook(raw, cwd):
    return subprocess.run(
        [sys.executable, str(SCRIPTS / "subagent_gate.py")],
        input=raw,
        capture_output=True,
        text=True,
        cwd=str(cwd),
        env={**_env_with_root(cwd)},
    )


def test_an_empty_payload_is_deferred(tmp_path):
    _write_policy(tmp_path, "deny")
    proc = _raw_hook("", tmp_path)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert proc.stdout.strip() == ""
    assert not (tmp_path / "out" / "subagent-gate.log").exists()


def test_a_failure_is_logged_as_failing_open_and_prints_nothing(tmp_path):
    _write_policy(tmp_path, "deny")
    proc = _raw_hook("this is not json", tmp_path)
    assert proc.returncode == 0
    assert proc.stdout == "", proc.stdout
    log = (tmp_path / "out" / "subagent-gate.log").read_text(encoding="utf-8")
    (record,) = log.splitlines()
    tool, decision, reason = record.split("\t", 2)
    assert (tool, decision) == ("?", "allow"), record
    assert reason.startswith("gate error, failing open"), record


def test_an_unwritable_log_changes_no_decision(tmp_path):
    _write_policy(tmp_path, "deny")
    (tmp_path / "out").write_text("a file where the log directory would be\n")
    proc = run_hook({"tool_name": "Task"}, tmp_path)
    assert proc.returncode == 2, proc.stdout + proc.stderr
    out = json.loads(proc.stdout)
    assert out["hookSpecificOutput"]["permissionDecision"] == "deny"
