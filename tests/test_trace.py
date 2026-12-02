"""trace.py: orphan detection and the --require-verified DevStg-Impl criterion.

WI-277 split this module by behavior boundary. What stays here is the
scaffold-driven half: the strict/schema gates, the verification-category
buckets (Test / Vouch / Demonstrated / Critique), the Drafted exemptions, and
the generated report/HTML render. WI-521 slice 3 moved the IF-### interface-seam
tier to tests/test_trace_interfaces.py; the pure in-process rule decisions moved
to tests/test_trace_rules.py, the git-backed re-acceptance brief to
tests/test_trace_briefs.py.

Implements: TC-001
"""

import os
import re
import sys

import pytest
from conftest import (
    KIT,
    load_script,
    make_minimal_project,
    record_ids,
    run_py,
)
from test_checker_census import BAD_ACT, WATERMARK, plant

# SR-002 is a genuine (accepted, non-Drafted) orphan: Status=Accepted, so the
# derived-gate Drafted exemption (WI-089) does NOT apply and the decomposition
# rules still fire. A Drafted SR would be exempt — see the WI-089 section below.
ORPHAN_SR = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status
SR-001,Addition,SN-001,"The system shall add two numbers.","Realizes SN-001.","add(1,2) == 3",,M,Test,Accepted
SR-002,Orphaned,SN-001,"The system shall do something untested.","Demo orphan.","n/a",,M,Test,Accepted
"""


def test_happy_chain_is_orphan_free(scaffold):
    make_minimal_project(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "orphans=0" in proc.stdout


def test_verified_triple_prints_when_only_mechanized_is_nonzero(scaffold):
    # WI-466: the summary line's print guard used to read `(demonstrated_verified
    # or vouched_verified)`, so a nonzero mechanized-only count — the common
    # case, and what a happy-chain minimal project produces (SR-001 is
    # Test/Accepted) — silently hid the whole triple once the other two legs
    # drained to zero (re-tier v2 S3, log 2026-08-16e: SR-034/SR-036 were the
    # registry's only demonstrated-verified rows and both flipped Modified).
    make_minimal_project(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "verified-mechanized=1" in proc.stdout
    assert "verified-demonstrated=0" in proc.stdout
    assert "verified-vouched=0" in proc.stdout


def test_orphan_sr_fails_strict(scaffold):
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "system-requirements.csv").write_text(
        ORPHAN_SR, encoding="utf-8"
    )
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "SR SR-002 has no LLR" in report
    assert "SR SR-002 has no test (TC)" in report


NO_SN_SR = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status
SR-001,Addition,,"The system shall add two numbers.","Rootless.","add(1,2) == 3",,M,Test,Accepted
"""


def test_sr_with_no_sn_link_is_an_orphan(scaffold):
    # DevStg-Reqs's "every SR links >=1 SN" is machine-checked from the orphan sweep (not
    # only at DevStg-Impl --strict-schema): an SR with an empty SN-Refs fails --strict
    # whenever the needs registry provides real SN ids.
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "system-requirements.csv").write_text(
        NO_SN_SR, encoding="utf-8"
    )
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "SR SR-001 links no SN" in report
    # ... and the un-referenced SN is reported from its own side too.
    assert "SN SN-001 has no SR" in report


PARENTLESS_LLRS = (
    "LLR-ID,SR-Refs,Title,Module,CodeSymbol,Detail,TestRefs,Status\n"
    'LLR-001,SR-001,Pure adder,src/demo,add,"Pure function: two numbers -> sum.",'
    "(see TC),Accepted\n"
    'LLR-002,,Loose part,src/demo,add,"A part naming no requirement.",(see TC),'
    "Accepted\n"
)
PARENTLESS_TCS = (
    "TC-ID,Verifies,Level,Method,Tier,Parameters,Expected,Automated,Evidence,Status\n"
    'TC-001,SR-001;LLR-001;LLR-002,Unit,call add and assert the sum,Smoke,"a=1; b=2",'
    '"Satisfies SR-001 AcceptanceCriteria",Yes,tests/test_demo.py::test_add_sr001,'
    "Accepted\n"
    'TC-002,,Unit,call add,Smoke,"a=1; b=2","the sum",Yes,'
    "tests/test_demo.py::test_add_sr001,Accepted\n"
)


def test_a_design_row_or_a_case_with_no_parent_is_an_orphan(scaffold):
    # The orphan set's middle clause: a design row naming no requirement and a
    # test case verifying nothing are each an orphan the strict run fails on,
    # the report naming each at-fault id.
    make_minimal_project(scaffold)
    req = scaffold / "docs" / "requirements"
    (req / "low-level-requirements.csv").write_text(PARENTLESS_LLRS, encoding="utf-8")
    (scaffold / "docs" / "test" / "test-cases.csv").write_text(
        PARENTLESS_TCS, encoding="utf-8"
    )
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "LLR LLR-002 has no SR parent" in report, report
    assert "TC TC-002 verifies nothing" in report, report


def test_an_example_row_joins_nothing_and_orphans_nothing(scaffold):
    # A row whose id ends -000 is the template's example: it is never part of
    # the join, so an example requirement with no design row or test case is
    # no orphan, where the same row under a real id is one.
    make_minimal_project(scaffold)
    path = scaffold / "docs" / "requirements" / "system-requirements.csv"
    base = path.read_text(encoding="utf-8")
    row = (
        '{},Example,SN-001,"The system shall do an example.","r.","n/a",,M,Test,'
        "Accepted\n"
    )
    path.write_text(base + row.format("SR-000"), encoding="utf-8")
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "SR-000 has no" not in report, report
    path.write_text(base + row.format("SR-009"), encoding="utf-8")
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "SR SR-009 has no LLR" in report, report


def test_strict_integrity_ignores_orphans_but_fails_bad_ids(scaffold):
    """Implements: TC-002"""
    # The pre-commit floor: orphans (a gate criterion) pass, a malformed id (an
    # always-invalid state) fails.
    make_minimal_project(scaffold)
    srs = scaffold / "docs" / "requirements" / "system-requirements.csv"
    srs.write_text(ORPHAN_SR, encoding="utf-8")
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    srs.write_text(ORPHAN_SR.replace("SR-002", "SR-2x"), encoding="utf-8")
    proc = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert proc.returncode == 1
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "malformed" in report


# SR-002 is Status=Modified — a RETIRED value since D-9 step 7, and deliberately
# kept here as the mid-migration fixture. The phase scoping of --require-verified
# is what these tests exercise, so the row has to be one the checks FLAGS: a Drafted
# SR is exempt from --require-verified entirely (WI-089, a different axis), and
# `Accepted`/`Founded` both pass, which leaves no LIVE value that reaches the checks.
# The cost is that this fixture also fails the enum floor, which
# `test_phase_scopes_require_verified` states rather than works around. Every
# row carries its Phase: in a phased spine a row with no Phase cell is itself an
# integrity finding, which is not the property these tests drive.
PHASED_SRS = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status,Phase
SR-001,Addition,SN-001,"The system shall add two numbers.","Realizes SN-001.","add(1,2) == 3",,M,Test,Accepted,v1
SR-002,Future thing,SN-001,"The system shall do a v2 thing.","Realizes SN-001 later.","v2 behavior",,S,Test,Modified,v2
"""

# LLR-002 is Drafted: its SR-002 is not accepted, and an accepted child under
# an unaccepted parent is an integrity finding of its own (parent first).
PHASED_LLRS = """LLR-ID,SR-Refs,Title,Module,CodeSymbol,Detail,TestRefs,Status,Phase
LLR-001,SR-001,Pure adder,src/demo,add,"Pure function: two numbers -> sum.",(see TC),Accepted,v1
LLR-002,SR-002,Future part,src/future,todo,"Drafted decomposition of the v2 SR.",(see TC),Drafted,v2
"""

PHASED_TCS = """TC-ID,Verifies,Level,Method,Tier,Parameters,Expected,Automated,Status,Phase
TC-001,SR-001;LLR-001,Unit,call add and assert the sum,Smoke,"a=1; b=2","Satisfies SR-001 AcceptanceCriteria",Yes,Accepted,v1
TC-002,SR-002;LLR-002,Unit,planned v2 test,Full,,"Satisfies SR-002 AcceptanceCriteria",Yes,Drafted,v2
"""


def make_phased_project(scaffold):
    make_minimal_project(scaffold)
    req = scaffold / "docs" / "requirements"
    (req / "system-requirements.csv").write_text(PHASED_SRS, encoding="utf-8")
    (req / "low-level-requirements.csv").write_text(PHASED_LLRS, encoding="utf-8")
    (scaffold / "docs" / "test" / "test-cases.csv").write_text(
        PHASED_TCS, encoding="utf-8"
    )


def test_phase_scopes_require_verified(scaffold):
    """A v2 SR that is not yet Accepted fails an unscoped DevStg-Impl check; a
    `--phase v1` closure DEFERS it explicitly, and the deferral is reported.

    THE ASSERTIONS MOVED FROM EXIT CODES TO COUNTERS AT D-9 STEPS 7/8, and the
    reason is the fixture, not the property. `--require-verified`'s population
    is now unreachable-by-cell for a conformant repo — every live value either
    stands the checks down or passes it — so the only row that can drive this test
    is the mid-migration one PHASED_SRS carries, whose out-of-vocabulary Status
    ALSO fails the always-on integrity floor. The exit code therefore stays 1
    throughout and can no longer tell the deferred run from the scoped one.
    `status-findings=` / `phase-deferred=` can, and they are what the phase
    scoping actually moves."""
    make_phased_project(scaffold)
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict", "--require-verified"], cwd=scaffold)
    assert proc.returncode == 1
    assert "status-findings=1" in proc.stdout

    proc = run_py(
        ["scripts/trace.py", "--strict", "--require-verified", "--phase", "v1"],
        cwd=scaffold,
    )
    # DEFERRED: the checks stood down for the out-of-phase row...
    assert "status-findings=0" in proc.stdout, proc.stdout
    assert "phase-deferred=1" in proc.stdout
    # ...and the ONLY thing still failing is the enum floor, which is phase-blind
    # BY DESIGN: an unmigrated word is wrong at any stage, in any phase.
    assert "integrity=1" in proc.stdout
    assert "not in the closed vocabulary" in proc.stdout
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "Phase-deferred (explicitly out of scope)" in report
    assert "SR SR-002 (Phase=v2)" in report

    # Cumulative closure: once v2 is in scope, the unblessed SR is flagged again.
    proc = run_py(
        ["scripts/trace.py", "--strict", "--require-verified", "--phase", "v1,v2"],
        cwd=scaffold,
    )
    assert proc.returncode == 1
    assert "status-findings=1" in proc.stdout
    assert "phase-deferred=0" in proc.stdout or "phase-deferred=" not in proc.stdout


def test_phase_blind_orphan_rules_still_apply(scaffold):
    # Tagging an SR v2 never exempts it from decomposition/coverage: drop its
    # TC and the trace fails even under --phase v1.
    make_phased_project(scaffold)
    (scaffold / "docs" / "test" / "test-cases.csv").write_text(
        PHASED_TCS.replace(
            "TC-002,SR-002;LLR-002,Unit,planned v2 test,Full,,"
            '"Satisfies SR-002 AcceptanceCriteria",Yes,Drafted,v2\n',
            "",
        ),
        encoding="utf-8",
    )
    proc = run_py(
        ["scripts/trace.py", "--strict", "--require-verified", "--phase", "v1"],
        cwd=scaffold,
    )
    assert proc.returncode == 1
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "SR SR-002 has no test (TC)" in report


def test_check_py_passes_phase_to_trace():
    from conftest import load_script

    check = load_script("check")
    trace_cmd = next(
        s[2]
        for s in check.steps(80, "full", "DevStg-Impl", "v1")
        if s[0] == "traceability"
    )
    assert "--phase" in trace_cmd and "v1" in trace_cmd
    # No phase given -> no --phase flag; DevStg-Tests never carries --require-verified.
    trace_cmd = next(
        s[2] for s in check.steps(80, "full", "DevStg-Impl") if s[0] == "traceability"
    )
    assert "--phase" not in trace_cmd


# --- WI-1.7: the verification method that rests on someone's word (Vouch) ----

# A Vouch SR: the operator's recorded word, no code to decompose (so
# LLR-exempt), but it still needs a TC that records who vouched and when.
VOUCH_SRS = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status
SR-001,Addition,SN-001,"The system shall add two numbers.","Realizes SN-001.","add(1,2) == 3",,M,Test,Accepted
SR-002,Theme mood fit,SN-001,"The main theme shall match the mood brief.","Subjective; no automated check.","Creative lead records pass against the brief.",,H,Vouch,Accepted
"""

VOUCH_TCS = """TC-ID,Verifies,Level,Method,Tier,Parameters,Expected,Automated,Evidence,Status
TC-001,SR-001;LLR-001,Unit,call add and assert the sum,Smoke,"a=1; b=2","Satisfies SR-001 AcceptanceCriteria",Yes,tests/test_demo.py::test_add_sr001,Accepted
TC-002,SR-002,System,creative review of the theme,Release,"vouched-by=A. Rivera; vouched-on=2026-07-02","Recorded pass judgment for SR-002",No,,Accepted
"""


def make_attest_project(scaffold):
    make_minimal_project(scaffold)
    req = scaffold / "docs" / "requirements"
    (req / "system-requirements.csv").write_text(VOUCH_SRS, encoding="utf-8")
    (scaffold / "docs" / "test" / "test-cases.csv").write_text(
        VOUCH_TCS, encoding="utf-8"
    )
    record_ids(scaffold)


def test_a_vouch_sr_is_llr_exempt_but_needs_tc(scaffold):
    # SR-002 (Vouch) has no LLR yet is not an orphan; it still needs its TC.
    make_attest_project(scaffold)
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "SR SR-002 has no LLR" not in report
    # Drop its TC -> now it is an orphan (every SR needs >=1 TC regardless of method).
    (scaffold / "docs" / "test" / "test-cases.csv").write_text(
        VOUCH_TCS.replace(
            "TC-002,SR-002,System,creative review of the theme,Release,"
            '"vouched-by=A. Rivera; vouched-on=2026-07-02",'
            '"Recorded pass judgment for SR-002",No,,Accepted\n',
            "",
        ),
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "SR SR-002 has no test (TC)" in report


def test_a_verified_vouch_sr_passes_and_is_surfaced_distinctly(scaffold):
    # Under --require-verified (DevStg-Impl), a Vouch SR marked Accepted passes, and the
    # report surfaces it in the three-way verification-basis split (WI-259) so the
    # trust footprint is auditable: SR-001 is mechanized (Test), SR-002 attested.
    make_attest_project(scaffold)
    proc = run_py(
        ["scripts/trace.py", "--strict", "--require-verified", "--strict-schema"],
        cwd=scaffold,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "verified-mechanized=1" in proc.stdout
    assert "verified-demonstrated=0" in proc.stdout
    assert "verified-vouched=1" in proc.stdout
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "Verification basis (mechanized / demonstrated / vouched)" in report
    assert "Vouched (Vouch): 1 — SR-002" in report
    assert "Accepted SRs — vouched (operator, §4) | 1 |" in report
    assert "Accepted SRs — mechanized (Test) | 1 |" in report
    assert "Accepted SRs — demonstrated/observed | 0 |" in report


def test_vouch_is_in_the_verification_vocabulary(scaffold):
    # --strict-schema must accept Vouch (not reject it as out-of-vocabulary).
    make_attest_project(scaffold)
    proc = run_py(["scripts/trace.py", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "SR-002 has VerificationMethod=" not in report  # no enum-violation finding


# --- WI-259: --require-verified is method-blind; the split has a third bucket ---

# A non-Test, non-Vouch SR (Analysis here — representative of the
# Demonstration/Manual/Analysis/Inspection/Critique family): its Accepted state
# rests on a human observing an outcome, not a runnable check. Analysis is
# LLR-exempt so it decomposes to a TC alone. SR-001 stays the mechanized (Test)
# control.
DEMO_SRS = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status
SR-001,Addition,SN-001,"The system shall add two numbers.","Realizes SN-001.","add(1,2) == 3",,M,Test,Accepted
SR-002,Analyzed property,SN-001,"The system shall hold an analyzed property.","Judged by analysis, no runnable check.","An analyst records the property holds.",,H,Analysis,Accepted
"""

DEMO_TCS = """TC-ID,Verifies,Level,Method,Tier,Parameters,Expected,Automated,Evidence,Status
TC-001,SR-001;LLR-001,Unit,call add and assert the sum,Smoke,"a=1; b=2","Satisfies SR-001 AcceptanceCriteria",Yes,tests/test_demo.py::test_add_sr001,Accepted
TC-002,SR-002,System,analyze the property against the model,Release,"analyst=A. Rivera; analyzed-on=2026-07-21","Recorded analysis pass for SR-002",No,,Accepted
"""


def make_demo_project(scaffold):
    make_minimal_project(scaffold)
    req = scaffold / "docs" / "requirements"
    (req / "system-requirements.csv").write_text(DEMO_SRS, encoding="utf-8")
    (scaffold / "docs" / "test" / "test-cases.csv").write_text(
        DEMO_TCS, encoding="utf-8"
    )
    record_ids(scaffold)


def test_demonstrated_sr_is_its_own_category_and_gate_required(scaffold):
    # M-5/WI-259: a non-Test, non-Vouch Accepted SR is reported in its own
    # "demonstrated/observed" bucket (never folded into mechanized), listed by id
    # so the audit sees it.
    make_demo_project(scaffold)
    proc = run_py(
        ["scripts/trace.py", "--strict", "--require-verified", "--strict-schema"],
        cwd=scaffold,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "verified-mechanized=1" in proc.stdout
    assert "verified-demonstrated=1" in proc.stdout
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "Accepted SRs — mechanized (Test) | 1 |" in report
    assert "Accepted SRs — demonstrated/observed | 1 |" in report
    # Listed by id under demonstrated/observed — not miscounted as mechanized.
    assert "Demonstrated/observed" in report and "SR-002" in report

    # The headline widening (M-5): regress SR-002 to Modified. sr_bar already
    # caps it at DevStg-Tests, but the OLD --require-verified (VerificationMethod=Test only)
    # silently PASSED it. The widened checks now flags it, naming the real method.
    csv_path = scaffold / "docs" / "requirements" / "system-requirements.csv"
    csv_path.write_text(
        DEMO_SRS.replace(",H,Analysis,Accepted", ",H,Analysis,Modified"),
        encoding="utf-8",
    )
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict", "--require-verified"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "status-findings=1" in proc.stdout
    assert "VerificationMethod=Analysis but Status=Modified" in proc.stdout
    assert "DevStg-Impl requires Accepted" in proc.stdout


# --- WI-068: the Critique verification value ----------------------------------

# A Critique SR: subjective acceptance judged by an independent critical eye
# against a rubric. Unlike Vouch, its artifact is PRODUCED BY CODE (only the
# acceptance is perceptual), so it is NOT LLR-exempt.
CRITIQUE_SRS = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status
SR-001,Addition,SN-001,"The system shall add two numbers.","Realizes SN-001.","add(1,2) == 3",,M,Test,Accepted
SR-002,Render realism,SN-001,"The rendered scene shall look realistic.","Subjective; judged by a critic against a rubric.","Critic judges the render against docs/rubrics/render.md anchors.",,S,Critique,Accepted
"""

CRITIQUE_TCS = """TC-ID,Verifies,Level,Method,Tier,Parameters,Expected,Automated,Evidence,Status
TC-001,SR-001;LLR-001,Unit,call add and assert the sum,Smoke,"a=1; b=2","Satisfies SR-001 AcceptanceCriteria",Yes,tests/test_demo.py::test_add_sr001,Accepted
TC-002,SR-002,System,critique the render against the rubric,Release,"rubric=docs/rubrics/render.md; artifact=render.png","Critic APPROVE per the rubric anchors",No,,Accepted
"""


def make_critique_project(scaffold):
    # SR-002 is Critique with NO LLR (the minimal chain keeps only LLR-001).
    make_minimal_project(scaffold)
    req = scaffold / "docs" / "requirements"
    (req / "system-requirements.csv").write_text(CRITIQUE_SRS, encoding="utf-8")
    (scaffold / "docs" / "test" / "test-cases.csv").write_text(
        CRITIQUE_TCS, encoding="utf-8"
    )


def test_critique_verification_value(scaffold):
    """Implements: TC-086"""
    make_critique_project(scaffold)
    # 1) Critique is in the closed Verification vocabulary: --strict-schema does
    #    not flag it as out-of-vocabulary.
    proc = run_py(["scripts/trace.py", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "SR-002 has VerificationMethod=" not in report
    # 2) A Critique SR is NOT LLR-exempt (unlike Vouch): SR-002 has no LLR, so it
    #    is an orphan (the artifact is produced by code — only acceptance is
    #    subjective).
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "SR SR-002 has no LLR" in report
    # 3) An unknown Verification value is still rejected.
    (scaffold / "docs" / "requirements" / "system-requirements.csv").write_text(
        CRITIQUE_SRS.replace(",Critique,", ",Perceptual,"), encoding="utf-8"
    )
    proc = run_py(["scripts/trace.py", "--strict", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 1
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "Perceptual" in report  # the out-of-vocabulary finding


# --- Thread 1: generated traceability views (outline + Mermaid + HTML) ---------


def _outline_section(report):
    """The text-outline block of report.md (between its two view headings)."""
    start = report.index("## Traceability outline")
    return report[start : report.index("## Traceability graph")]


def test_report_has_text_outline_and_mermaid_graph(scaffold):
    make_minimal_project(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    # The Mermaid DAG view is present.
    assert "```mermaid" in report
    assert "graph LR" in report
    # The text outline shows the minimal chain SN-001 -> SR-001 -> LLR-001 -> TC-001,
    # in nesting order.
    outline = _outline_section(report)
    positions = [outline.index(i) for i in ("SN-001", "SR-001", "LLR-001", "TC-001")]
    assert positions == sorted(positions), outline


def test_orphan_node_flagged_in_outline_and_graph(scaffold):
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "system-requirements.csv").write_text(
        ORPHAN_SR, encoding="utf-8"
    )
    proc = run_py(["scripts/trace.py"], cwd=scaffold)  # views render regardless of exit
    assert proc.returncode == 0, proc.stdout + proc.stderr
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    # Mermaid: the orphan (Accepted) SR-002 gets the distinct class.
    assert "classDef orphan" in report
    assert "class SR_002 orphan" in report
    # Outline: the same node carries an inline flag on its own line.
    sr002 = next(
        ln
        for ln in _outline_section(report).splitlines()
        if ln.strip().startswith("- SR-002")
    )
    assert "[orphan]" in sr002


def test_html_view_is_self_contained(scaffold):
    make_minimal_project(scaffold)
    proc = run_py(["scripts/trace.py", "--html"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    html_path = scaffold / "docs" / "test" / "report.html"
    assert html_path.exists()
    html = html_path.read_text(encoding="utf-8")
    assert "<!DOCTYPE html>" in html
    assert "<details" in html  # collapsible tree
    assert "<script" not in html  # zero JS — self-contained


# SR-002 an accepted orphan, SR-003 a Drafted row (decomposition-exempt), so
# the views carry one node of each marked kind.
ORPHAN_AND_DRAFT_SR = ORPHAN_SR + (
    'SR-003,Later,SN-001,"The system shall do a later thing.","Drafted.","n/a",,'
    "S,Test,Drafted\n"
)


def test_the_html_view_labels_each_node_and_a_run_without_the_flag_leaves_it(
    scaffold,
):
    # Asked for, the page carries the forest with every node's status, orphan
    # flag and title, the orphan and the drafted row marked by their classes,
    # its styles inline. A run that does not ask for it writes no page, so the
    # last one stays as it was.
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "system-requirements.csv").write_text(
        ORPHAN_AND_DRAFT_SR, encoding="utf-8"
    )
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--html"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    html_path = scaffold / "docs" / "test" / "report.html"
    html = html_path.read_text(encoding="utf-8")
    assert "<style>" in html and "<link" not in html
    assert (
        '<div class="leaf orphan">SR-002 [Accepted] [orphan] — Orphaned</div>' in html
    )
    assert '<div class="leaf draft">SR-003 [Drafted] — Later</div>' in html
    assert "<summary>SR-001 [Accepted] — Addition</summary>" in html
    html_path.write_text("an earlier page\n", encoding="utf-8")
    proc = run_py(["scripts/trace.py"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert html_path.read_text(encoding="utf-8") == "an earlier page\n"


def test_every_checking_run_writes_the_report_anew(scaffold):
    # The report is the run's, not an accumulation: a run rewrites it whole, so
    # nothing an earlier run (or a hand) left in it survives.
    make_minimal_project(scaffold)
    report = scaffold / "docs" / "test" / "report.md"
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text("STALE LINE FROM AN EARLIER RUN\n", encoding="utf-8")
    proc = run_py(["scripts/trace.py"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    text = report.read_text(encoding="utf-8")
    assert "STALE LINE FROM AN EARLIER RUN" not in text
    assert text.startswith("# Coverage & Traceability Report")
    assert "## SR -> LLR -> TC matrix" in text


def test_the_console_caps_each_failing_class_and_closes_on_the_summary(scaffold):
    # Under the strict flag the failing findings print on stdout, ten lines a
    # class and one line counting the rest, which the report lists whole; the
    # advisories print as warning lines; the last line is the summary.
    make_minimal_project(scaffold)
    orphans = "".join(
        'SR-{n},Orphan {n},SN-001,"The system shall do {n}.","r.","n/a",,M,Test,'
        "Accepted\n".format(n=n)
        for n in range(101, 112)
    )
    (scaffold / "docs" / "requirements" / "system-requirements.csv").write_text(
        ORPHAN_SR.splitlines(keepends=True)[0]
        + ORPHAN_SR.splitlines(keepends=True)[1]
        + orphans,
        encoding="utf-8",
    )
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    lines = proc.stdout.splitlines()
    assert len([ln for ln in lines if ln.startswith("FINDING (orphan): ")]) == 10
    assert "... +12 more orphan finding(s) in the report" in lines
    assert any(ln.startswith("WARNING (advisory): ") for ln in lines)
    assert lines[-1].startswith("Traceability: ") and "orphans=22" in lines[-1]
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert len([n for n in range(101, 112) if f"SR SR-{n} has no LLR" in report]) == 11


def test_the_status_class_is_cut_at_ten_lines_too(scaffold):
    # Eleven requirements reading a status the verification criterion does not
    # bless: under the strict flag the status class prints ten finding lines
    # and one line counting the rest the report lists.
    make_minimal_project(scaffold)
    path = scaffold / "docs" / "requirements" / "system-requirements.csv"
    head, first = path.read_text(encoding="utf-8").splitlines(keepends=True)[:2]
    extra = "".join(
        'SR-{n},Thing {n},SN-001,"The system shall do {n}.","r.","n/a",,M,Test,'
        "Modified\n".format(n=n)
        for n in range(101, 111)
    )
    path.write_text(
        head + first.replace(",M,Test,Accepted", ",M,Test,Modified") + extra,
        encoding="utf-8",
    )
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict", "--require-verified"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    lines = proc.stdout.splitlines()
    status = [ln for ln in lines if ln.startswith("FINDING (status): ")]
    assert len(status) == 10, lines
    assert "... +1 more status finding(s) in the report" in lines, lines
    assert lines[-1].startswith("Traceability: ") and "status-findings=11" in lines[-1]


def test_the_engine_is_a_load_call_then_a_judging_call(scaffold):
    # The orphan and status engine is offered as two library calls: loading
    # returns the registries' rows, an absent optional registry loading empty,
    # and judging returns the findings over the loaded rows and the repository
    # files and settings its checks read. A docs tree with no registry at all
    # loads and judges to no finding.
    trace = load_script("trace")
    empty = trace.load_registries(scaffold / "nothing-here" / "docs")
    assert (empty.srs, empty.llrs, empty.tcs, empty.ifs) == ([], [], [], [])
    findings = trace.analyze(empty, trace.AnalysisFlags(require_verified=True))
    assert (findings.orphans, findings.status_findings) == ([], [])
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "system-requirements.csv").write_text(
        ORPHAN_SR, encoding="utf-8"
    )
    reg = trace.load_registries(scaffold / "docs")
    assert [r["SR-ID"] for r in reg.srs] == ["SR-001", "SR-002"]
    findings = trace.analyze(reg, trace.AnalysisFlags())
    assert "SR SR-002 has no test (TC)" in findings.orphans


def test_a_writer_arm_or_the_listing_runs_no_check(scaffold):
    # Asked for a writer arm or the test listing, the run does only that: the
    # strict flag beside it gates nothing and no report is written, though
    # the registries hold an orphan the same strict run fails on.
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "system-requirements.csv").write_text(
        ORPHAN_SR, encoding="utf-8"
    )
    record_ids(scaffold)
    report = scaffold / "docs" / "test" / "report.md"
    assert run_py(["scripts/trace.py", "--strict"], cwd=scaffold).returncode == 1
    report.unlink()
    proc = run_py(["scripts/trace.py", "--strict", "--bump-ids"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert not report.exists()
    proc = run_py(
        ["scripts/trace.py", "--strict", "--tests-for", "no-such-file"], cwd=scaffold
    )
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "no file an Implements: tag names" in proc.stderr, proc.stderr
    assert "FINDING" not in proc.stdout and not report.exists()


def test_gitignore_ignores_the_html_artifact(scaffold):
    gitignore = (scaffold / ".gitignore").read_text(encoding="utf-8")
    assert "docs/test/report.html" in gitignore


# --- Thread 5: the optional Lifecycle tag is a schema-safe extra column ---------

LIFECYCLE_SRS = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status,Lifecycle
SR-001,Addition,SN-001,"The system shall add two numbers.","Realizes SN-001.","add(1,2) == 3",,M,Test,Accepted,Startup
"""


def test_lifecycle_column_is_schema_safe(scaffold):
    # An SR carrying an optional Lifecycle column (mirroring Area) must pass even
    # the strictest schema check: trace.py validates a fixed REQUIRED_FIELDS
    # allow-list and tolerates unknown extra columns, so no downstream migration
    # is forced (process.md §4 "Lifecycle phase").
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "system-requirements.csv").write_text(
        LIFECYCLE_SRS, encoding="utf-8"
    )
    proc = run_py(
        ["scripts/trace.py", "--strict", "--strict-schema", "--no-placeholders"],
        cwd=scaffold,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr


ASPECT_SRS = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status,Aspect
SR-001,Addition,SN-001,"The system shall add two numbers.","Realizes SN-001.","add(1,2) == 3",,M,Test,Accepted,perf
"""


def test_aspect_column_is_schema_safe(scaffold):
    # Multi-module scoping groups a module's rows by the optional `Aspect` tag on
    # SR/TC (process.md §10). Like `Lifecycle`, `Aspect` is an extra column outside
    # REQUIRED_FIELDS, so a module-tagged registry passes the strictest schema
    # check with no downstream migration — the precedent that makes module-scoped
    # review a convention over existing columns rather than new machinery.
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "system-requirements.csv").write_text(
        ASPECT_SRS, encoding="utf-8"
    )
    proc = run_py(
        ["scripts/trace.py", "--strict", "--strict-schema", "--no-placeholders"],
        cwd=scaffold,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr


# --- Thread 35: Area is a first-class (still optional) SR column ---------------

ASPECT_MIXED_SRS = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status,Aspect
SR-001,Addition,SN-001,"The system shall add two numbers.","Realizes SN-001.","add(1,2) == 3",,M,Test,Accepted,perf
SR-002,Addition report,SN-001,"The system shall report the sum.","Realizes SN-001.","Sum is printed.",,M,Vouch,Accepted,
"""


def _template_keys(name, table, example_id):
    """The keys the shipped template's `-000` example row declares.

    Since the carrier cutover a template has no header line: the
    example row IS the schema, so "the shipped registry carries column X" is
    "the example row sets key X". ORDER is not asserted — TOML key order in a
    table carries no meaning, so an ordering assertion here would pin a fact the
    format does not have."""
    import tomllib

    text = (KIT / "registries" / name).read_text(encoding="utf-8")
    return tomllib.loads(text)[table][example_id]


def test_shipped_sr_template_carries_aspect_column():
    # The shipped schema declares Aspect — the ruled cross-cutting review
    # grouping (sitting-2 decision 10) that replaced the free-text Area column —
    # so a project records it without inventing its own extra column (the
    # Finance-Auditor field report), and the retired name is GONE rather than
    # left beside it.
    keys = _template_keys("system-requirements.template.toml", "requirement", "SR-000")
    assert "aspect" in keys
    assert "area" not in keys
    # ...and it is guidance an author can act on, not an empty placeholder — the
    # failure this replaces was a column present in name only. It must also name
    # the CLOSED value set, since an author cannot honour a vocabulary the
    # template does not state.
    assert keys["aspect"].strip()
    for value in (
        "process",
        "trajectory",
        "unattended-loop",
        "connectivity",
        "perf",
        "portability",
    ):
        assert value in keys["aspect"], value


def test_shipped_tc_template_carries_evidence_column():
    # Thread 51: the shipped TC schema carries Evidence so the concrete test
    # location has a first-class home and stops overloading Parameters (which
    # stays dimensional, the gen_cases grammar). Both must be declared, and
    # distinctly — the defect was one standing in for the other.
    keys = _template_keys("test-cases.template.toml", "test", "TC-000")
    assert "evidence" in keys and "parameters" in keys
    assert keys["evidence"] != keys["parameters"]
    assert "phase" in keys and "status" in keys


def test_aspect_values_yield_report_section(scaffold):
    # A registry with real Aspect values gets a per-aspect SR count in the
    # report — report-only: the run keeps passing, and blank cells count as
    # untagged (a row that is not cross-cutting carries no aspect, by the rule).
    make_minimal_project(scaffold)
    req = scaffold / "docs" / "requirements"
    (req / "system-requirements.csv").write_text(ASPECT_MIXED_SRS, encoding="utf-8")
    (req / "low-level-requirements.csv").write_text(
        "LLR-ID,SR-Refs,Title,Module,CodeSymbol,Detail,TestRefs,Status\n"
        'LLR-001,SR-001,Pure adder,src/demo,add,"Two numbers -> sum.",(see TC),Accepted\n',
        encoding="utf-8",
    )
    (scaffold / "docs" / "test" / "test-cases.csv").write_text(
        "TC-ID,Verifies,Level,Method,Tier,Parameters,Expected,Automated,Status\n"
        'TC-001,SR-001;LLR-001,Unit,call add,Smoke,"a=1; b=2",Sum,Yes,Accepted\n'
        "TC-002,SR-002,Manual,read the report,Full,,Sum printed,No,Accepted\n",
        encoding="utf-8",
    )
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "## SRs by aspect (report-only)" in report
    assert "- perf: 1" in report
    assert "- (no aspect): 1" in report


def test_out_of_vocabulary_aspect_is_a_schema_finding(scaffold):
    """Implements: TC-189"""
    # THE CLOSED VOCABULARY, DRIVEN (sitting-2 decision 10, executed by the
    # WI-451 re-tier). The point of closing it is that the retired free-text
    # `Area` let 31 values accrete, 25 of which were a component by another
    # name. A value outside the ruled six is now a --strict-schema finding that
    # NAMES the row and the allowed set — a checker that only says "invalid"
    # teaches the next author nothing.
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "system-requirements.csv").write_text(
        ASPECT_SRS.replace(",perf\n", ",Parallel dispatch\n"), encoding="utf-8"
    )
    # Reported at the schema tier, and GATING only under --strict — the same
    # severity contract its VerificationMethod/Tier siblings carry.
    proc = run_py(["scripts/trace.py", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "schema-findings=1" in proc.stdout
    # ...and under --strict it GATES and the finding names the row, the
    # offending value and the allowed set.
    strict = run_py(["scripts/trace.py", "--strict", "--strict-schema"], cwd=scaffold)
    assert strict.returncode == 1, strict.stdout + strict.stderr
    assert "SR-001" in strict.stdout
    assert "Parallel dispatch" in strict.stdout
    assert "portability" in strict.stdout, "the allowed set must be reported"


def test_strict_schema_alone_says_on_its_summary_line_that_it_does_not_fail(
    scaffold,
):
    # Exit 0 without --strict is the pinned contract (the test above); the
    # summary line states it, so findings printed beside exit 0 are not read
    # as a gate that missed them.
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "system-requirements.csv").write_text(
        ASPECT_SRS.replace(",perf\n", ",Parallel dispatch\n"), encoding="utf-8"
    )
    proc = run_py(["scripts/trace.py", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert (
        "schema-findings=1 (reported, not failing: --strict-schema fails the run "
        "only with --strict)" in proc.stdout
    )
    strict = run_py(["scripts/trace.py", "--strict", "--strict-schema"], cwd=scaffold)
    assert strict.returncode == 1, strict.stdout + strict.stderr
    assert "not failing" not in strict.stdout


def test_blank_aspect_is_never_a_schema_finding(scaffold):
    # The complement, and it is the ruled behaviour rather than a leniency: an
    # aspect is a REVIEW grouping, so a requirement that is not cross-cutting
    # carries none. "Portability's homelessness is not a defect" is the ruling's
    # own phrasing; a checker that demanded a value on every row would push
    # authors straight back to inventing component-shaped ones.
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "system-requirements.csv").write_text(
        ASPECT_SRS.replace(",perf\n", ",\n"), encoding="utf-8"
    )
    proc = run_py(["scripts/trace.py", "--strict", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "schema-findings=0" in proc.stdout


def test_no_aspect_values_no_report_section(scaffold):
    # The minimal project's registry has no Aspect column at all: the section
    # must be absent, not rendered empty (legacy CSVs see zero change).
    make_minimal_project(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "SRs by aspect" not in report


def test_require_verified_flags_an_UNMIGRATED_status(scaffold):
    """The checks' surviving population since D-9 steps 7/8, and it is smaller
    than it was — stated rather than discovered.

    Under the closed enum every LIVE value either stands the checks down
    (`Drafted`, pre-acceptance) or passes it (`Accepted`, `Founded`), so a
    conformant repo can no longer reach this finding by cell. The case that
    remains is the one that matters most: a DOWNSTREAM repo mid-migration
    whose rows still read `Modified` (or `Implemented`, or anything else) must
    not pass a DevStg-Impl gate silently. So the fixture drives an
    out-of-vocabulary value deliberately, and asserts BOTH findings — this checks
    ("this row is not blessed") and the integrity floor ("this word is not in
    the vocabulary"). Two findings for one fault is the right count: they
    answer different questions, and only the second survives if the checks are
    never run.
    """
    make_minimal_project(scaffold)
    csv_path = scaffold / "docs" / "requirements" / "system-requirements.csv"
    csv_path.write_text(
        csv_path.read_text(encoding="utf-8").replace(
            ",M,Test,Accepted", ",M,Test,Modified"
        ),
        encoding="utf-8",
    )
    # Without the flag: the ENUM floor already names it (D-9 correction C1 —
    # a retired word is wrong at any stage, so it does not wait for the top
    # checks). This used to read "still a clean trace"; the closure is what
    # changed, and it changed in the loud direction.
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "not in the closed vocabulary" in proc.stdout
    assert "status-findings=" not in proc.stdout  # the checks did not run
    # With the flag: the unblessed Test SR fails the DevStg-Impl checks too.
    proc = run_py(["scripts/trace.py", "--strict", "--require-verified"], cwd=scaffold)
    assert proc.returncode == 1
    assert "status-findings=1" in proc.stdout
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "DevStg-Impl requires Accepted" in report


def test_require_verified_passes_EVERY_blessed_value(scaffold):
    """The mutation half, and the one that would have failed silently: D-9
    step 8 armed `Founded`, and a check run reading `is_accepted` alone would have
    FLAGGED every row that reached the top rung — an arming that fails what it
    promotes. Both blessed values pass; `Drafted` stands the checks down."""
    make_minimal_project(scaffold)
    csv_path = scaffold / "docs" / "requirements" / "system-requirements.csv"
    original = csv_path.read_text(encoding="utf-8")
    for value in ("Accepted", "Founded", "Drafted"):
        csv_path.write_text(
            original.replace(",M,Test,Accepted", ",M,Test," + value),
            encoding="utf-8",
        )
        proc = run_py(
            ["scripts/trace.py", "--strict-integrity", "--require-verified"],
            cwd=scaffold,
        )
        assert "status-findings=0" in proc.stdout, value + proc.stdout
        assert "not in the closed vocabulary" not in proc.stdout, value


# --- WI-089: the Drafted artifact state + decomposition exemption ---------------
# The derived-gate model (docs/archive/specs/derived-gate-model.2026-07-20.md §3) lets a requirement
# be drafted in the LIVE spine before it is decomposed: a `Drafted` SR/LLR is exempt
# from the child-completeness orphan rules and the --require-verified criterion,
# retiring the -000/off-spine workaround. Parent-linkage + integrity still apply.

# SR-002 is Drafted with NO LLR and NO TC (undecomposed), but it links SN-001. It
# must NOT orphan. SR-001 keeps the fully-traced happy chain.
DRAFT_SR = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status
SR-001,Addition,SN-001,"The system shall add two numbers.","Realizes SN-001.","add(1,2) == 3",,M,Test,Accepted
SR-002,Drafted requirement,SN-001,"The system shall do a not-yet-decomposed thing.","Being drafted requirement-first.","some measurable outcome",,M,Test,Drafted
"""


def test_draft_sr_is_exempt_from_decomposition(scaffold):
    # A Drafted SR with no LLR/TC lives in the live spine without orphaning.
    make_minimal_project(scaffold)
    srs = scaffold / "docs" / "requirements" / "system-requirements.csv"
    srs.write_text(DRAFT_SR, encoding="utf-8")
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "orphans=0" in proc.stdout
    assert "drafts=1" in proc.stdout
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "SR SR-002 has no LLR" not in report
    assert "SR SR-002 has no test (TC)" not in report
    assert "## Drafted artifacts (decomposition-exempt)" in report
    assert "SR-002 — Drafted requirement" in report
    # Accept it (Drafted -> Accepted) and the decomposition rules fire again.
    srs.write_text(
        DRAFT_SR.replace(",M,Test,Drafted", ",M,Test,Accepted"), encoding="utf-8"
    )
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "SR SR-002 has no LLR" in report
    assert "SR SR-002 has no test (TC)" in report


# A Drafted LLR decomposing SR-001 but with no TC: exempt from the "no TC" rule.
DRAFT_LLRS = """LLR-ID,SR-Refs,Title,Module,CodeSymbol,Detail,TestRefs,Status
LLR-001,SR-001,Pure adder,src/demo,add,"Pure function: two numbers -> sum.",(see TC),Accepted
LLR-002,SR-001,Drafted sub-part,src/demo,addfast,"A not-yet-tested decomposition.",(see TC),Drafted
"""


def test_an_unplaced_design_row_changes_no_exit_code(scaffold):
    """Implements: TC-480"""
    # The minimal project's one design row is verified by a case naming no
    # interface, so it sits nowhere: counted on the report, and the check passes.
    make_minimal_project(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "placement: 0 design row(s) placed, 1 unplaced (LLR-001)" in proc.stdout


def test_draft_llr_is_exempt_from_tc_rule(scaffold):
    """Implements: TC-485"""
    make_minimal_project(scaffold)
    llrs = scaffold / "docs" / "requirements" / "low-level-requirements.csv"
    llrs.write_text(DRAFT_LLRS, encoding="utf-8")
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "LLR LLR-002 has no test (TC)" not in report
    # Mark it Accepted and the missing TC is an orphan again.
    llrs.write_text(
        DRAFT_LLRS.replace("(see TC),Drafted", "(see TC),Accepted"), encoding="utf-8"
    )
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "LLR LLR-002 has no test (TC)" in report


# SR-002 is fully decomposed (LLR-002 + TC-002) so ONLY the status axis varies:
# Drafted -> exempt from --require-verified; Accepted -> flagged.
RV_SRS = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status
SR-001,Addition,SN-001,"The system shall add two numbers.","Realizes SN-001.","add(1,2) == 3",,M,Test,Accepted
SR-002,Drafted requirement,SN-001,"The system shall do a drafted thing.","Being drafted.","some measurable outcome",,M,Test,Drafted
"""
RV_LLRS = """LLR-ID,SR-Refs,Title,Module,CodeSymbol,Detail,TestRefs,Status
LLR-001,SR-001,Pure adder,src/demo,add,"Pure function: two numbers -> sum.",(see TC),Accepted
LLR-002,SR-002,Drafted sub-part,src/demo,addfast,"A drafted decomposition.",(see TC),Drafted
"""
RV_TCS = """TC-ID,Verifies,Level,Method,Tier,Parameters,Expected,Automated,Evidence,Status
TC-001,SR-001;LLR-001,Unit,call add and assert the sum,Smoke,"a=1; b=2","Satisfies SR-001 AcceptanceCriteria",Yes,tests/test_demo.py::test_add_sr001,Accepted
TC-002,SR-002;LLR-002,Unit,drafted test,Full,,"Satisfies SR-002 AcceptanceCriteria",No,,Drafted
"""


def test_draft_sr_is_exempt_from_require_verified(scaffold):
    make_minimal_project(scaffold)
    req = scaffold / "docs" / "requirements"
    (req / "system-requirements.csv").write_text(RV_SRS, encoding="utf-8")
    (req / "low-level-requirements.csv").write_text(RV_LLRS, encoding="utf-8")
    srs = req / "system-requirements.csv"
    (scaffold / "docs" / "test" / "test-cases.csv").write_text(RV_TCS, encoding="utf-8")
    # Drafted SR-002 is pre-acceptance: --require-verified does not flag it.
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict", "--require-verified"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "status-findings=0" in proc.stdout
    # Accepting it (VerificationMethod=Test, not yet `Accepted`) flags it.
    srs.write_text(
        RV_SRS.replace(",M,Test,Drafted", ",M,Test,Modified"), encoding="utf-8"
    )
    proc = run_py(["scripts/trace.py", "--strict", "--require-verified"], cwd=scaffold)
    assert proc.returncode == 1
    assert "status-findings=1" in proc.stdout


def test_draft_sr_still_needs_sn_and_stays_integral(scaffold):
    # The Drafted exemption is scoped to child-completeness: parent-linkage (the SN
    # link) and id integrity still apply to a Drafted row.
    make_minimal_project(scaffold)
    srs = scaffold / "docs" / "requirements" / "system-requirements.csv"
    # A Drafted SR with an empty SN-Refs still orphans (SN linkage is not exempt).
    srs.write_text(
        DRAFT_SR.replace(
            "SR-002,Drafted requirement,SN-001,", "SR-002,Drafted requirement,,"
        ),
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1
    assert "SR SR-002 links no SN" in (
        scaffold / "docs" / "test" / "report.md"
    ).read_text(encoding="utf-8")
    # A malformed Drafted id still fails the always-on integrity floor.
    srs.write_text(DRAFT_SR.replace("SR-002", "SR-2x"), encoding="utf-8")
    proc = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert proc.returncode == 1
    assert "malformed" in (scaffold / "docs" / "test" / "report.md").read_text(
        encoding="utf-8"
    )


# --- WI-090: SN maturity via section-as-state ---------------------------------
# An SN under a heading whose text contains "draft" is unaccepted (DevStg-Below) and exempt
# from the "every SN needs an SR" rule; SNs under any other heading are accepted.

DRAFT_SN_MD = """# Stakeholder Needs (SN-###)

## Core needs

| SN-ID | Need | Why | Priority | Acceptance intent |
|---|---|---|---|---|
| SN-001 | Add two numbers. | Demo. | M | add(1,2) gives 3. |

## Draft needs (unaccepted)

| SN-ID | Need | Why | Priority | Acceptance intent |
|---|---|---|---|---|
| SN-002 | A not-yet-decomposed need. | Being drafted. | S | TBD. |
"""


def test_draft_sn_is_exempt_from_sr_rule(scaffold):
    make_minimal_project(scaffold)
    sn = scaffold / "docs" / "requirements" / "stakeholder-needs.md"
    sn.write_text(DRAFT_SN_MD, encoding="utf-8")
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "drafts=1" in proc.stdout
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "SN SN-002 has no SR" not in report
    assert "SN-002 (SN, unaccepted section)" in report
    # The DAG flags the draft SN like a Status=Drafted row.
    assert "class SN_002 draft" in report
    # Accept SN-002 by moving its row under a non-draft heading -> the SN-with-no-SR
    # rule fires again (it now claims to be a real need with no decomposition).
    accepted = DRAFT_SN_MD.replace("## Draft needs (unaccepted)", "## More core needs")
    sn.write_text(accepted, encoding="utf-8")
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1
    assert "SN SN-002 has no SR" in (
        scaffold / "docs" / "test" / "report.md"
    ).read_text(encoding="utf-8")


def test_sn_draft_ids_reader():
    from conftest import load_script

    trace = load_script("trace")
    assert trace.sn_draft_ids(DRAFT_SN_MD, ".md") == {"SN-002"}
    # A -000 placeholder in a draft section is excluded (like every other scan).
    assert trace.sn_draft_ids("## Draft needs\nSN-000 SN-005\n", ".md") == {"SN-005"}
    # No draft heading -> nothing is draft (the accepted default).
    assert trace.sn_draft_ids("# Needs\n\n## Core\nSN-001\n", ".md") == set()
    # The "draft" match is on the heading text, case-insensitive, not the body.
    assert trace.sn_draft_ids("## DRAFT items\nSN-009\n", ".md") == {"SN-009"}


def test_predicate_markers_are_word_bounded():
    # WI-106 L2: a pinning marker must match on a WORD BOUNDARY. "per"/"within"
    # pin a comparative AC, but a word merely CONTAINING them ("proper",
    # "wrapper") must not silently suppress the warn-only advisory.
    from conftest import load_script

    trace = load_script("trace")

    def warns(ac):
        found = trace.ac_advisories([{"SR-ID": "SR-101", "AcceptanceCriteria": ac}])
        return bool(found)

    # A genuine pinning marker (word or symbol) suppresses the advisory...
    assert not warns("output identical, as per the enumerated list")
    assert not warns("identical: output == expected")
    # ...but the same comparative with only an incidental substring now warns
    # (the boundary-blind substring used to pin "identical" via "proper").
    assert warns("identical in the proper format")
    assert warns("the wrapper output is identical")
    # A bare comparative with no marker at all still warns (unchanged baseline).
    assert warns("indistinguishable from the reference")


# --- WI-188: the accepted-phase completeness rule -----------------------------
TRACE = load_script("trace")


def _real(sr=(), llr=(), tc=()):
    """The {label: [dict-rows]} shape phase_accepted_findings takes — minimal
    id/Status/Phase columns are all the rule reads."""
    import csv
    import io

    def rows(idcol, data):
        text = "{},Status,Phase\n".format(idcol) + "\n".join(data)
        return list(csv.DictReader(io.StringIO(text)))

    return {
        "SR": rows("SR-ID", sr),
        "LLR": rows("LLR-ID", llr),
        "TC": rows("TC-ID", tc),
    }


def test_phase_accepted_rule_arms_and_fires():
    """Implements: TC-003"""
    f = TRACE.phase_accepted_findings
    # Unarmed: nothing phased -> vacuous (a fully-blank downstream registry).
    assert f(_real(["SR-001,Accepted,", "SR-002,Accepted,"])) == []
    # Armed by SR-001's phase; SR-002 accepted with a blank phase -> one finding.
    fired = f(_real(["SR-001,Accepted,1", "SR-002,Accepted,"]))
    assert len(fired) == 1 and "SR-002" in fired[0]
    # An unparseable accepted phase fails (armed by SR-001).
    fired = f(_real(["SR-001,Accepted,1", "SR-002,Accepted,later"]))
    assert len(fired) == 1 and "SR-002" in fired[0]
    # A Drafted row may leave Phase blank even when armed.
    assert f(_real(["SR-001,Accepted,1", "SR-002,Drafted,"])) == []
    # The rule spans LLR and TC too, not just SR.
    fired = f(
        _real(["SR-001,Accepted,1"], ["LLR-001,Accepted,"], ["TC-001,Accepted,2"])
    )
    assert len(fired) == 1 and "LLR-001" in fired[0]


def test_phase_accepted_rule_is_numeric_only():
    """Implements: TC-003"""
    # Operator ruling 2026-08-01 (WI-402): once armed, an accepted Phase cell is a
    # BARE INTEGER — digits only, full cell. A prefixed label still digit-parses
    # (phase_num is untouched, so legacy labels keep arming/filtering/deriving —
    # grandfathering), but the literal joins (--phase/--accept scope match,
    # check_trajectory's per-phase= vs [phase]-[gN] anchor join) miss it
    # SILENTLY, which is worse than a crash — so the live cell must be numeric.
    f = TRACE.phase_accepted_findings
    # A vN-tagged accepted registry now arms the rule AND fails it, per cell
    # (the pre-WI-402 vN-passes compatibility guarantee, deliberately retired).
    fired = f(_real(["SR-001,Accepted,v1", "SR-002,Accepted,v2"]))
    assert len(fired) == 2
    assert all("bare integer" in msg for msg in fired)
    # A single prefixed cell beside bare integers fires alone, naming the row.
    fired = f(_real(["SR-001,Accepted,1", "SR-002,Accepted,P1"]))
    assert len(fired) == 1 and "SR-002" in fired[0]
    # Bare integers keep passing (surrounding whitespace is stripped, not judged).
    assert f(_real(["SR-001,Accepted,1", "SR-002,Accepted, 2 "])) == []
    # A Drafted row is exempt even with a prefixed cell (its phase is not yet
    # accepted scope; it takes its bare number at acceptance).
    assert f(_real(["SR-001,Accepted,1", "SR-002,Drafted,v9"])) == []


def _phase_scaffold(scaffold, sr="1", llr="1", tc="1"):
    """Append a Phase column (a value per registry) to a scaffold's spine CSVs."""
    req = scaffold / "docs" / "requirements"
    for path, val in (
        (req / "system-requirements.csv", sr),
        (req / "low-level-requirements.csv", llr),
        (scaffold / "docs" / "test" / "test-cases.csv", tc),
    ):
        lines = [
            ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()
        ]
        lines[0] += ",Phase"
        lines[1:] = [ln + "," + val for ln in lines[1:]]
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_phased_scaffold_passes_strict_schema(scaffold):
    """Implements: TC-003"""
    # A fully phased spine (arming the rule) with every accepted row numeric passes.
    make_minimal_project(scaffold)
    _phase_scaffold(scaffold, sr="1", llr="1", tc="1")
    proc = run_py(["scripts/trace.py", "--strict", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_accepted_blank_phase_fails_strict_schema(scaffold):
    """Implements: TC-003"""
    # Armed by the SR/LLR phases; the accepted TC left blank is a schema finding
    # that gates under --strict (the schema tier's standing exit convention).
    make_minimal_project(scaffold)
    _phase_scaffold(scaffold, sr="1", llr="1", tc="")
    proc = run_py(["scripts/trace.py", "--strict", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "accepted but its Phase" in report and "TC-001" in report


def test_accepted_prefixed_phase_fails_strict_schema(scaffold):
    """Implements: TC-003"""
    # WI-402: a prefixed-but-parseable cell (P1) arms the rule (digit-extract
    # arming) and fails it — the silently-vacuous literal-join shape, now a
    # schema finding rather than a quiet disarm.
    make_minimal_project(scaffold)
    _phase_scaffold(scaffold, sr="1", llr="1", tc="P1")
    proc = run_py(["scripts/trace.py", "--strict", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "accepted but its Phase" in report and "TC-001" in report
    assert "bare integer" in report


def test_a_paraphrase_prints_a_warning_and_a_report_line_and_keeps_the_exit(
    scaffold,
):
    """Implements: TC-128"""
    make_minimal_project(scaffold)
    llrs = scaffold / "docs" / "requirements" / "low-level-requirements.csv"
    llrs.write_text(
        llrs.read_text(encoding="utf-8").replace(
            '"Pure function: two numbers -> sum."', '"The system adds two numbers."'
        ),
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    line = "LLR LLR-001 Detail mostly re-words SR-001"
    assert any(
        out.startswith("WARNING (advisory): " + line)
        for out in proc.stdout.splitlines()
    ), proc.stdout
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "- " + line in report
    assert "paraphrase-advisories=1" in proc.stdout


# --- repo-review 2026-07-21 regressions ---------------------------------------


def test_require_verified_strips_padded_verification_cell(scaffold):
    # M-1: a padded '"Test "' cell must not create a false PASS. The original bug
    # was that --require-verified matched Verification == "Test" unstripped, so a
    # padded cell was silently skipped. WI-259 widened the checks to every accepted
    # SR of any method, so a padded cell can no longer skip it on the method axis
    # either — a not-Accepted accepted SR is flagged regardless of its method cell.
    make_minimal_project(scaffold)
    csv_path = scaffold / "docs" / "requirements" / "system-requirements.csv"
    csv_path.write_text(
        csv_path.read_text(encoding="utf-8").replace(
            ",M,Test,Accepted", ',M,"Test ",Modified'
        ),
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict", "--require-verified"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "DevStg-Impl requires Accepted" in proc.stdout


def test_strict_failure_prints_findings_to_console(scaffold):
    # M-3: the gitignored report must not be the only place failing rows
    # appear — a --strict failure names the rows on stdout (check.py's "print
    # the real output" checks), capped per class.
    make_minimal_project(scaffold)
    csv_path = scaffold / "docs" / "requirements" / "system-requirements.csv"
    text = csv_path.read_text(encoding="utf-8")
    row = next(ln for ln in text.splitlines() if ln.startswith("SR-001,"))
    csv_path.write_text(
        text + row.replace("SR-001", "SR-009", 1) + "\n", encoding="utf-8"
    )
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "FINDING (orphan): SR SR-009" in proc.stdout


def test_sn_integrity_flags_duplicate_and_double_state_ids():
    # L-4: the SN tier (prose registry) gets the duplicate-id protection every
    # CSV tier already has — repeated table rows, and an id under both a draft
    # and a non-draft heading (simultaneously exempt and accepted).
    trace = load_script("trace")
    text = (
        "# Needs\n"
        "|SN-001| a | b | c |\n"
        "|SN-001| again | b | c |\n"
        "## Drafted candidates\n"
        "|SN-002| c | d | e |\n"
        "## Accepted\n"
        "|SN-002| c2 | d | e |\n"
        "|SN-000| placeholder | x | y |\n"
    )
    found = trace.sn_integrity_findings(text)
    assert any("SN-001 is duplicated" in f for f in found), found
    assert any(
        "SN-002 appears under both a draft and a non-draft heading" in f for f in found
    ), found
    assert not any("SN-000" in f for f in found)  # -000 placeholders exempt
    assert trace.sn_integrity_findings("# Needs\n|SN-001| a |\n") == []


def test_integrity_flags_content_row_with_blank_id():
    # L-5: a row whose id cell alone was deleted must be an integrity finding —
    # previously it silently vanished from every join and passed the floor.
    trace = load_script("trace")
    found = trace.integrity_findings("SR", [{"SR-ID": "", "Title": "lost row"}])
    assert any("non-empty cells but no SR-ID" in f for f in found), found
    # Fully blank rows stay a non-finding (a trailing newline is not damage).
    assert trace.integrity_findings("SR", [{"SR-ID": "", "Title": " "}]) == []


def test_both_component_carriers_at_once_is_refused(scaffold):
    # The same house rule, pinned for the OTHER registry WI-443 converted —
    # the adversarial round found the components half untested, and a refusal
    # held by one registry's test does not hold its sibling's.
    make_minimal_project(scaffold)
    req = scaffold / "docs" / "requirements"
    assert (req / "components.toml").exists()
    (req / "components.csv").write_text(
        "CMP-ID,Name,Mission,State,Notes\n",
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode != 0
    assert "REFUSED" in (proc.stdout + proc.stderr)
    assert "BOTH carriers" in (proc.stdout + proc.stderr)


def test_the_provenance_allow_file_is_read_token_scoped(tmp_path):
    # `docs/provenance-allow`, the reviewed exception list for the citation-frame
    # advisory. Its key is `<ROW-ID> <Cell> <token>` — THREE fields — and the
    # third is what the whole design turns on: the earlier row/cell key
    # suppressed a whole cell while every entry justified one token, which was
    # measured hiding 67 unadjudicated tokens over 22 live rows.
    trace = load_script("trace")

    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "provenance-allow").write_text(
        "# a comment line declares nothing\n"
        "\n"
        "SR-040 Rationale investigated 2026-08-18 — the carrier-less residue.\n"
        "TC-040 Method CORRECTED 2026-08-18 — the other half of the tripwire.\n"
        "SR-101 Rationale   MINTED   out of  SR-140 — whitespace is collapsed.\n"
        "SR-102 Rationale added 2026-08-16 no separator so this declares nothing\n"
        "SR-103 Rationale — two fields before the separator declare nothing\n"
        "SR-104 — one field declares nothing\n",
        encoding="utf-8",
    )
    allow = trace.load_provenance_allow(tmp_path)

    assert trace.is_allowed(allow, "SR-040", "Rationale", "investigated 2026-08-18")
    assert trace.is_allowed(allow, "TC-040", "Method", "CORRECTED 2026-08-18")
    # Whitespace is collapsed on BOTH sides, so a cell that wraps mid-token still
    # matches the entry that names it; case is folded for the same reason.
    assert trace.is_allowed(allow, "SR-101", "Rationale", "MINTED out of SR-140")
    assert trace.is_allowed(allow, "SR-101", "Rationale", "minted out of\n  SR-140")
    # A malformed entry declares NOTHING — fail-soft in the LOUD direction, so
    # the worst it can do is leave a finding reported.
    assert not trace.is_allowed(allow, "SR-102", "Rationale", "added 2026-08-16")
    assert not trace.is_allowed(allow, "SR-103", "Rationale", "added 2026-08-16")
    assert not trace.is_allowed(allow, "SR-104", "Rationale", "added 2026-08-16")
    # Right row, right cell, DIFFERENT token: still reported. This is the whole
    # point of the token scope — an allowed frame never covers its neighbours.
    assert not trace.is_allowed(allow, "SR-040", "Rationale", "added 2026-08-16")
    assert not trace.is_allowed(allow, "SR-040", "Title", "investigated 2026-08-18")
    # An absent file is an empty set, never a crash.
    assert trace.load_provenance_allow(tmp_path / "nowhere") == set()


def test_this_repos_own_provenance_allow_entries_all_still_bite():
    # A reviewed exception that no longer matches anything is a claim nobody is
    # checking — and the token-scoped migration makes that failure mode real,
    # because re-wording an allowed cell now orphans its entry instead of
    # silently laundering whatever replaced it. Three pre-migration entries were
    # already dead this way (IF-123/127/130, whose reason named the PROVISIONAL
    # marker, which is not a citation token) and were retired rather than kept.
    trace = load_script("trace")
    text = load_script("trace_text")
    spine_carrier = load_script("spine_carrier")
    root = KIT.parent
    allow = trace.load_provenance_allow(root)
    # ANTI-VACUITY, and it may no longer be "the list is non-empty". OI-34's and
    # OI-37's executions retired the last two groups of entries, so an EMPTY list
    # is the file's legitimate resting state — the intended end for an exception
    # (the marker leaves the cell and the entry goes with it), not a reader that
    # silently returned nothing. The guard that survives that and still catches
    # what the non-empty one was reaching for is ONE KEY PER DECLARING LINE: a
    # parse that drops entries fails it at every population size, zero included,
    # and a line in this repo's own file that declares nothing fails it too.
    declared = [
        ln
        for ln in (root / trace.PROVENANCE_ALLOW)
        .read_text(encoding="utf-8-sig")
        .splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    assert len(allow) == len(declared), (
        "docs/provenance-allow has {} declaring line(s) but the reader yielded "
        "{} key(s): {}".format(len(declared), len(allow), declared)
    )
    # ...and when the population IS zero, SAY SO IN THE RUN (2026-08-20, the
    # batch review's MINOR-14). The one-key-per-line guard above is real at
    # every size, but the LIVENESS sweep below has nothing to sweep with an
    # empty list, and a dot in the output reads exactly like a list that was
    # checked. A skip is the honest render of "this half did not run".
    if not declared:
        pytest.skip(
            "docs/provenance-allow declares nothing — the one-key-per-line "
            "guard above held at zero population, and the liveness sweep below "
            "has no entry to match against a live token"
        )

    tiers = (
        ("SR-ID", ("Title", "Requirement", "Rationale", "AcceptanceCriteria")),
        ("LLR-ID", ("Title", "Detail", "Rationale")),
        ("TC-ID", ("Method", "Expected", "Parameters")),
        ("IF-ID", ("Notes", "Rationale")),
        ("CMP-ID", ("Name", "Notes")),
        ("EXT-ID", ("Name", "Description", "Notes")),
    )
    live = set()
    for path in sorted((root / "docs").rglob("*.toml")):
        for key, cols in tiers:
            for row in spine_carrier.load(path, key):
                rid = str(row.get(key) or "").strip()
                if not rid or text.is_example(rid):
                    continue
                for col in cols:
                    reason = col in text.REASON_CELLS or key == "IF-ID"
                    for _, token in text.provenance_tokens(row.get(col), reason):
                        live.add(text.allow_key(rid, col, token))
    dead = sorted(k for k in allow if k not in live)
    assert not dead, "provenance-allow entries matching no live token: {}".format(dead)


# --- OI-41 ARM 1: the allow entry NAMES the open item it defers ---------------


def _allow_repo(tmp_path, entries, oi_rows='[open_item.OI-5]\nstatus = "pending"\n'):
    """A repo carrying only the two files ARM 1 reads: the allow file and the
    open-items registry (omitted entirely when `oi_rows` is None)."""
    (tmp_path / "docs" / "requirements").mkdir(parents=True, exist_ok=True)
    (tmp_path / "docs" / "provenance-allow").write_text(entries, encoding="utf-8")
    if oi_rows is not None:
        (tmp_path / "docs" / "requirements" / "open-items.toml").write_text(
            oi_rows, encoding="utf-8"
        )
    return tmp_path


def test_an_allow_entry_names_the_open_item_it_defers(tmp_path):
    # ARM 1 (OI-41 ruled (e), 2026-08-20). The 19 entries this replaced PROMISED
    # an open-item row in prose and produced none: the promise and the queue were
    # two unconnected artifacts. As a FIELD the bad state is unrepresentable, and
    # it has no false positives — which is why it is hard at birth.
    trace = load_script("trace")
    root = _allow_repo(
        tmp_path,
        "# a comment declares nothing\n"
        "SR-001 Rationale added 2026-08-16 — OI-5: the reviewed reason.\n"
        "SR-002 Rationale added 2026-08-16 — no row is named here.\n"
        "SR-003 Rationale added 2026-08-16 — OI-99: a row that does not exist.\n",
    )
    entries = trace.parse_provenance_allow(root)
    assert [e["oi"] for e in entries] == ["OI-5", None, "OI-99"]
    findings = trace.provenance_allow_findings(entries, trace.open_item_states(root))
    assert len(findings) == 2, findings
    assert "SR-002 Rationale): the entry names no OI-###" in findings[0]
    assert "docs/provenance-allow:3" in findings[0]
    assert "SR-003" in findings[1] and "names OI-99, which has no row" in findings[1]
    # The compliant entry is quiet, and the KEY the suppression turns on is
    # unchanged by the new field — one parser, so the grammar that reports and
    # the grammar that silences cannot drift apart.
    assert trace.is_allowed(
        trace.load_provenance_allow(root), "SR-001", "Rationale", "added 2026-08-16"
    )


def test_the_allow_field_is_a_position_not_a_mention(tmp_path):
    # A field, not a phrase match: the id is the FIRST token of the reason. An id
    # discussed later in the sentence is prose — accepting it would re-introduce
    # exactly the "grabs items that are not applicable" failure the operator refused.
    trace = load_script("trace")
    root = _allow_repo(
        tmp_path,
        "SR-001 Rationale added 2026-08-16 — see the analysis under OI-5 someday.\n",
    )
    entries = trace.parse_provenance_allow(root)
    assert entries[0]["oi"] is None
    assert trace.provenance_allow_findings(entries, trace.open_item_states(root))


def test_a_ruled_row_still_satisfies_arm_1_and_no_registry_is_vacuous(tmp_path):
    # The row's STATE is deliberately NOT an arm here. Ruled-but-not-yet-executed
    # is a legal transient (the entry retires with the execution), and the count
    # contradiction it can hide is ARM 3's, which names the same entries once
    # rather than twice.
    trace = load_script("trace")
    entry = "SR-001 Rationale added 2026-08-16 — OI-5: ruled, execution owed.\n"
    ruled = _allow_repo(
        tmp_path / "ruled", entry, '[open_item.OI-5]\nstatus = "ruled"\n'
    )
    assert not trace.provenance_allow_findings(
        trace.parse_provenance_allow(ruled), trace.open_item_states(ruled)
    )
    # No registry at all -> the rule cannot run: demanding a row from a file the
    # repo does not have is a MIGRATION, and the always-on layer's own S-3 says
    # so in words (check_docs.check_status_surface). None, never {} — D-5.
    bare = _allow_repo(tmp_path / "bare", entry, oi_rows=None)
    assert trace.open_item_states(bare) is None
    assert not trace.provenance_allow_findings(trace.parse_provenance_allow(bare), None)


def test_a_line_the_grammar_cannot_read_is_REPORTED_not_silently_dropped(tmp_path):
    """PARSE HONESTY (2026-08-20, the batch review's MAJOR-6). "Fail-soft in the
    LOUD direction" was half true: dropping a malformed entry does un-silence the
    finding it was written for, but it also removes the entry from every COUNT —
    and OI-41's vacuity arm IS a count. One mistyped separator and an exception
    that a human reads as live counts as none, so the arm prints an all-clear
    over a surface that still defers."""
    trace = load_script("trace")
    root = _allow_repo(
        tmp_path,
        "# a comment declares nothing, and is not counted\n"
        "SR-001 Rationale added 2026-08-16 — OI-5: the reviewed reason.\n"
        "SR-002 Rationale added 2026-08-16 -- OI-5: a hyphen, not an em dash.\n"
        "SR-003 — OI-5: too few key fields to name a token.\n",
    )
    entries, unparsed = trace.read_provenance_allow(root)
    assert len(entries) == 1
    assert [ln for ln, _text in unparsed] == [3, 4]
    findings = trace.provenance_allow_parse_findings(root)
    assert len(findings) == 1, findings
    assert "docs/provenance-allow:3" in findings[0]
    assert "2 such line(s)" in findings[0]
    # The legal file says nothing at all.
    clean = _allow_repo(
        tmp_path / "clean",
        "SR-001 Rationale added 2026-08-16 — OI-5: the reviewed reason.\n",
    )
    assert trace.provenance_allow_parse_findings(clean) == []


def _file_pending_oi1(scaffold):
    """The open-item row the allow entries below name. The shipped template no
    longer carries a live OI-1 (WI-790 made its examples inert), so the fixture
    files its own pending row; OI-1 sits under the template's OI watermark of 2.
    trace's integrity floor reads the row's existence only, so no queued
    placeholder is needed for this check."""
    registry = scaffold / "docs" / "requirements" / "open-items.toml"
    text = registry.read_text(encoding="utf-8")
    registry.write_text(
        text
        + '\n[open_item.OI-1]\ntitle = "the reviewed reason"\nstatus = "pending"\n',
        encoding="utf-8",
    )


def test_an_unreadable_allow_line_reds_the_integrity_floor(scaffold):
    # Integrity-class like ARM 1's field rule, and for the same reason: the line
    # either parses or it does not, so there is no false positive to warn-first
    # about, and the always-on floor is the only pipe that runs at every gate.
    _file_pending_oi1(scaffold)
    (scaffold / "docs" / "provenance-allow").write_text(
        "SR-001 Rationale added 2026-08-16 -- OI-1: a hyphen, not an em dash.\n",
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    out = proc.stdout + proc.stderr
    assert proc.returncode == 1, out
    assert "DECLARES an exception and the grammar cannot read it" in out, out
    (scaffold / "docs" / "provenance-allow").write_text(
        "SR-001 Rationale added 2026-08-16 — OI-1: the reviewed reason.\n",
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_an_unresolved_allow_entry_reds_the_integrity_floor(scaffold):
    # HARD AT BIRTH, on the always-on floor the pre-commit hook runs: a field
    # with no false positives needs no warn-first program. The fixture files a
    # pending OI-1, so the repaired entry passes.
    _file_pending_oi1(scaffold)
    (scaffold / "docs" / "provenance-allow").write_text(
        "SR-001 Rationale added 2026-08-16 — owes an open-item row at the sitting.\n",
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "the entry names no OI-###" in proc.stdout + proc.stderr
    (scaffold / "docs" / "provenance-allow").write_text(
        "SR-001 Rationale added 2026-08-16 — OI-1: the reviewed reason.\n",
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr


# --- WI-1083: an acceptance-record finding prints once, under its own class ---
# The record's findings count in the integrity class (they gate the strict
# check and the integrity floor, and the summary counts them), but the console
# prints each one line, under the record's own label: the integrity lines
# leave it out, and their ten-line cut counts only what they leave unprinted.
# The trees reuse the census's one-fault act ledger and kit watermark.

RECORD_FINDING = "act entry 1: `seq` must be a positive integer, got 0"


def _trace_gated(tmp_path, monkeypatch, capsys, files, argv):
    """`(exit code, stdout lines)` of the check run in process on a tree of
    `files`, with git discovery fenced at the tree."""
    trace = load_script("trace")
    root = tmp_path / "tree"
    plant(root, files)
    for name in [k for k in os.environ if k.startswith("GIT_")]:
        monkeypatch.delenv(name)
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path))
    monkeypatch.setattr(sys, "argv", ["trace.py", "--root", str(root), *argv])
    try:
        trace.main()
        code = 0
    except SystemExit as exc:
        code = exc.code
    return code, capsys.readouterr().out.splitlines()


def _labels(lines, fragment):
    return [line.split(": ", 1)[0] for line in lines if fragment in line]


@pytest.mark.parametrize(
    "argv",
    [["--strict-integrity"], ["--strict"], ["--strict", "--strict-integrity"]],
    ids=["strict-integrity", "strict", "both"],
)
def test_an_acceptance_record_finding_prints_once_under_its_own_class(
    argv, tmp_path, monkeypatch, capsys
):
    # No watermark: its absence is an ordinary integrity finding beside the
    # record's, which must keep its own label.
    files = {"docs/archive/last_accepted/acts.toml": BAD_ACT}
    code, lines = _trace_gated(tmp_path, monkeypatch, capsys, files, argv)
    assert (
        code,
        _labels(lines, RECORD_FINDING),
        _labels(lines, "docs/id-watermark is missing"),
    ) == (1, ["FINDING (acceptance record)"], ["FINDING (integrity)"]), lines
    summary = lines[-1]
    assert summary.startswith("Traceability: "), lines
    assert "integrity=2" in summary and "acceptance-record=1" in summary, summary


def test_the_integrity_cut_counts_only_what_it_leaves_unprinted(
    tmp_path, monkeypatch, capsys
):
    # Eleven of the watermark's marks dropped: eleven ordinary integrity
    # findings, one more than the cut prints, beside the record's one.
    marks = re.findall(r"(?m)^[A-Z]+ = \d+\n", WATERMARK)
    kept = "".join(
        line for line in WATERMARK.splitlines(keepends=True) if line not in marks[9:]
    )
    assert len(marks[9:]) == 11
    files = {
        "docs/id-watermark": kept,
        "docs/archive/last_accepted/acts.toml": BAD_ACT,
    }
    code, lines = _trace_gated(
        tmp_path, monkeypatch, capsys, files, ["--strict-integrity"]
    )
    integrity = [line for line in lines if line.startswith("FINDING (integrity): ")]
    assert code == 1, lines
    assert len(integrity) == 10, lines
    assert not any(RECORD_FINDING in line for line in integrity), lines
    assert "... +1 more integrity finding(s) in the report" in lines, lines
    assert _labels(lines, RECORD_FINDING) == ["FINDING (acceptance record)"], lines
    assert "integrity=12" in lines[-1], lines
