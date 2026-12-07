"""The shared Windows job helpers (`kitlib.winjob`).

The module holds the job-object prototypes, the basic-accounting structure and
its reader that the session kill uses. It must import on every platform,
since the kit ships it to POSIX adopters too: kernel32 is touched only when
`win32()` is called. `agent_session` binds the moved names under its old
private names, so a caller reaching `agent_session._win32` or patching
`agent_session._job_active_processes` reaches the one shared definition. The
last case, on Windows only, reads a real joined job's CPU seconds over a
process tree whose descendants have exited (moved verbatim from the retired
smoke budget step's meter tests, WI-1113).
"""

import ctypes
import importlib.util
import subprocess
import sys

import pytest
from conftest import SCRIPTS, load_script

WINJOB = SCRIPTS / "kitlib" / "winjob.py"

ACCOUNTING_FIELDS = [
    "TotalUserTime",
    "TotalKernelTime",
    "ThisPeriodTotalUserTime",
    "ThisPeriodTotalKernelTime",
    "TotalPageFaultCount",
    "TotalProcesses",
    "ActiveProcesses",
    "TotalTerminatedProcesses",
]


def test_the_job_helpers_import_without_loading_kernel32(monkeypatch):
    """Implements: TC-374"""

    def refuse(*args, **kwargs):
        raise OSError("kernel32 must not load at import")

    monkeypatch.setattr(ctypes, "WinDLL", refuse, raising=False)
    spec = importlib.util.spec_from_file_location("winjob_fresh_import", WINJOB)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert [name for name, _ in module.JobAccounting._fields_] == ACCOUNTING_FIELDS


def test_agent_session_reaches_the_shared_helpers():
    """Implements: TC-374"""
    from kitlib import winjob

    agent_session = load_script("agent_session")
    assert agent_session._win32 is winjob.win32
    assert agent_session._JobAccounting is winjob.JobAccounting
    assert agent_session._job_active_processes is winjob.job_active_processes


def test_the_cpu_reader_sums_user_and_kernel_time(monkeypatch):
    """Implements: TC-374"""
    from kitlib import winjob

    class FakeKernel32:
        def QueryInformationJobObject(self, job, cls, info, size, returned):
            struct = info._obj
            struct.TotalUserTime = 12_500_000  # 1.25 s in 100 ns units
            struct.TotalKernelTime = 2_500_000  # 0.25 s
            return 1

    monkeypatch.setattr(winjob, "win32", lambda: (FakeKernel32(), None))
    assert winjob.job_cpu_seconds(object()) == 1.5


windows_only = pytest.mark.skipif(
    sys.platform != "win32", reason="job objects are Windows-only"
)

BURN = (
    "import time\n"
    "def burn(seconds):\n"
    "    end = time.process_time() + seconds\n"
    "    while time.process_time() < end:\n"
    "        pass\n"
)

JOINED_JOB_DRIVER = (
    BURN + "import subprocess, sys\n"
    "sys.path.insert(0, {scripts!r})\n"
    "from kitlib import winjob\n"
    "job = winjob.create_joined_job()\n"
    "burn(0.4)\n"
    "subprocess.run([sys.executable, '-c', {child!r}], check=True)\n"
    "print(winjob.job_cpu_seconds(job))\n"
)


@windows_only
def test_a_joined_job_counts_an_exited_grandchild(tmp_path):
    """Implements: TC-374"""
    # The driver burns, then waits on a child that waits on a burning
    # grandchild; both have exited when the driver reads its job.
    grandchild = BURN + "burn(0.4)\n"
    child = "import subprocess, sys\nsubprocess.run([sys.executable, '-c', {!r}], check=True)\n".format(
        grandchild
    )
    driver = tmp_path / "joined.py"
    driver.write_text(
        JOINED_JOB_DRIVER.format(scripts=str(SCRIPTS), child=child), encoding="utf-8"
    )
    proc = subprocess.run(
        [sys.executable, str(driver)], capture_output=True, text=True, timeout=120
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert float(proc.stdout.strip().splitlines()[-1]) >= 0.8
