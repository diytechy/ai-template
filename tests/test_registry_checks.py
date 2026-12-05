"""trace.py integrity / placeholder / schema checks and their harness wiring
(template-review findings F3 'placeholders → false pass' and F4 'data quality').

Implements: TC-002, TC-003
"""

from conftest import load_script, make_minimal_project, record_ids, run_py
import pytest


def sr_path(root):
    return root / "docs" / "requirements" / "system-requirements.csv"


def report_of(root):
    return (root / "docs" / "test" / "report.md").read_text(encoding="utf-8")


# --- Integrity: duplicate / malformed ids (always on; fail under --strict) -----

DUP_SRS = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status
SR-001,Addition,SN-001,"The system shall add.","r.","add(1,2) == 3",,M,Test,Accepted
SR-001,Duplicate,SN-001,"The system shall add again.","r.","dup",,M,Test,Accepted
"""

MALFORMED_SRS = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status
SR-XX,Addition,SN-001,"The system shall add.","r.","add(1,2) == 3",,M,Test,Accepted
"""


def test_duplicate_id_fails_strict(scaffold):
    make_minimal_project(scaffold)
    sr_path(scaffold).write_text(DUP_SRS, encoding="utf-8")
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "SR id SR-001 is duplicated" in report_of(scaffold)


def test_malformed_id_fails_strict(scaffold):
    make_minimal_project(scaffold)
    sr_path(scaffold).write_text(MALFORMED_SRS, encoding="utf-8")
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "is malformed" in report_of(scaffold)


ID_SPACES = ("SR", "LLR", "TC", "PB", "REPO", "MOD", "PART", "ASSET", "CMP", "IF")


@pytest.mark.parametrize("space", ID_SPACES)
def test_the_id_vocabulary_spans_the_ten_id_spaces(space):
    # Each of the ten id spaces is checked against its own pattern: a
    # well-formed id and an example row pass, a malformed id and a repeated
    # one are findings.
    trace = load_script("trace")
    key = trace.id_key(space)
    good = "{}-7".format(space)
    assert trace.integrity_findings(space, [{key: good}, {key: space + "-000"}]) == []
    (bad,) = trace.integrity_findings(space, [{key: space + "-x7"}])
    assert "malformed" in bad, bad
    (dup,) = trace.integrity_findings(space, [{key: good}, {key: good}])
    assert "duplicated" in dup, dup


def test_a_duplicate_id_fails_the_integrity_floor_alone(scaffold):
    # A duplicate id is an integrity finding, so the integrity floor alone
    # fails on it, as it does on a malformed id.
    make_minimal_project(scaffold)
    sr_path(scaffold).write_text(DUP_SRS, encoding="utf-8")
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "SR id SR-001 is duplicated" in report_of(scaffold)


# --- Structure: parsed column count must match the header (WI-1.15) ------------
# The Gilbert DevStg-Tests finding: unquoted commas inside Permutations sets (set{a,b,c})
# or free-text Rationale cells silently shift every later column; a compliant
# parser sees 12 columns against a 10-column header, and nothing failed until
# DevStg-Impl --strict-schema. Structure is integrity-class: wrong at any stage.

# Permutations cell `set{a,b}` unquoted -> 11 parsed columns vs the 10-col header.
UNQUOTED_COMMA_SRS = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status
SR-001,Addition,SN-001,"The system shall add.","r.","add(1,2) == 3",set{a,b},M,Test,Accepted
"""

# Same row properly quoted -> exactly 10 columns; the control must keep passing.
QUOTED_COMMA_SRS = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status
SR-001,Addition,SN-001,"The system shall add.","r.","add(1,2) == 3","set{a,b}",M,Test,Accepted
"""

# A short row (trailing cells lost, e.g. a hand-edit that ate the Status cell).
SHORT_ROW_SRS = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status
SR-001,Addition,SN-001,"The system shall add.","r.","add(1,2) == 3",,M
"""


def test_unquoted_comma_fails_strict_integrity_with_loud_detail(scaffold):
    make_minimal_project(scaffold)
    sr_path(scaffold).write_text(UNQUOTED_COMMA_SRS, encoding="utf-8")
    proc = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    report = report_of(scaffold)
    # Loud and actionable: file, row id, line, and expected/actual counts.
    assert "requirements/system-requirements.csv" in report
    assert "SR-001" in report
    assert "11 column(s)" in report
    assert "header has 10" in report


def test_unquoted_comma_fails_strict_too(scaffold):
    make_minimal_project(scaffold)
    sr_path(scaffold).write_text(UNQUOTED_COMMA_SRS, encoding="utf-8")
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr


def test_quoted_comma_control_passes(scaffold):
    make_minimal_project(scaffold)
    sr_path(scaffold).write_text(QUOTED_COMMA_SRS, encoding="utf-8")
    proc = run_py(["scripts/trace.py", "--strict", "--strict-integrity"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_short_row_fails_strict_integrity(scaffold):
    make_minimal_project(scaffold)
    sr_path(scaffold).write_text(SHORT_ROW_SRS, encoding="utf-8")
    proc = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "8 column(s)" in report_of(scaffold)


def test_structure_swept_across_all_registry_csvs(scaffold):
    # The sweep must cover every *.csv under docs/requirements/ + docs/test/ —
    # including registries trace.py never joins (procurement.csv) — so a
    # project-added off-spine registry can't rot silently. (This used
    # interfaces.csv until WI-443 moved that tier to the TOML carrier, where a
    # mis-columned row is not representable at all: the structure sweep is a
    # CSV-carrier rule, so it must be demonstrated on a registry still on CSV.)
    make_minimal_project(scaffold)
    part_csv = scaffold / "docs" / "requirements" / "procurement.csv"
    header = part_csv.read_text(encoding="utf-8").splitlines()[0]
    ncols = len(header.split(","))
    part_csv.write_text(
        header + "\n" + ",".join("x" for _ in range(ncols + 2)) + "\n",
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "requirements/procurement.csv" in report_of(scaffold)


def test_structure_ignores_blank_rows_and_quoted_newlines():
    # Unit level: a trailing blank line is not a finding; a quoted multi-line
    # cell parses as one row of the right width.
    trace = load_script("trace")
    import tempfile
    from pathlib import Path

    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "x.csv"
        p.write_text('A,B\n1,"two\nlines"\n\n', encoding="utf-8")
        assert trace.structure_findings(p, "x.csv") == []
        p.write_text("A,B\n1,2,3\n", encoding="utf-8")
        (finding,) = trace.structure_findings(p, "x.csv")
        assert "x.csv" in finding and "3 column(s)" in finding
        assert "header has 2" in finding


def test_harness_runs_registry_integrity_at_g1(scaffold):
    # Gate wiring: DevStg-Reqs gets the always-valid integrity floor (the Gilbert defect
    # class must fail at the FIRST gate, not surface at DevStg-Impl --strict-schema).
    check = load_script("check")
    # The integrity floor applies from the LOWEST rung — it is the one step
    # whose retired tag was a `{DevStg-Reqs}`-only membership set, which an
    # at-or-above rule cannot express (WI-498 slice 2): a structurally broken
    # registry is unreadable at every rung, so it is checked at every rung.
    low = check.resolve_plan("DevStg-Reqs", 80, "full", None, None)
    (step,) = [s for s in low if s[0] == "registry-integrity"]
    assert step[4] == "process" and step[1] == ()
    assert "--strict-integrity" in step[2]
    # End-to-end: a fresh scaffold passes DevStg-Reqs; a seeded misquote fails it.
    proc = run_py(
        ["scripts/check.py", "--stage", "DevStg-Reqs", "--lenient"], cwd=scaffold
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    make_minimal_project(scaffold)
    sr_path(scaffold).write_text(UNQUOTED_COMMA_SRS, encoding="utf-8")
    proc = run_py(
        ["scripts/check.py", "--stage", "DevStg-Reqs", "--lenient"], cwd=scaffold
    )
    assert proc.returncode != 0
    assert "RESULT: FAIL" in proc.stdout


# --- Integrity: SR/LLR citation coherence in a TC (Thread 50) ------------------
# A TC's combined `SR;LLR` citation is a convenience so one test covers both
# tiers, but it must not contradict the SR<->LLR link the LLR's SR-Refs records.
# Wrong at any stage -> integrity class (fails --strict-integrity).

_TWO_SRS = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status
SR-001,Addition,SN-001,"The system shall add.","r.","add(1,2) == 3",,M,Test,Accepted
SR-002,Subtraction,SN-001,"The system shall subtract.","r.","sub(3,1) == 2",,M,Test,Accepted
"""

_TWO_LLRS = """LLR-ID,SR-Refs,Title,Module,CodeSymbol,Detail,TestRefs,Status
LLR-001,SR-001,Pure adder,src/demo,add,"two numbers -> sum",(see TC),Accepted
LLR-002,SR-002,Pure subtractor,src/demo,sub,"two numbers -> difference",(see TC),Accepted
"""

# TC-002 cites SR-002 next to LLR-001, but LLR-001 decomposes SR-001 -> incoherent.
INCOHERENT_TCS = """TC-ID,Verifies,Level,Method,Tier,Parameters,Expected,Automated,Status
TC-001,SR-001;LLR-001,Unit,call add,Smoke,"a=1; b=2","Satisfies SR-001 AcceptanceCriteria",Yes,Accepted
TC-002,SR-002;LLR-001,Unit,call sub,Smoke,"a=3; b=1","Satisfies SR-002 AcceptanceCriteria",Yes,Accepted
"""

# Same chain, every LLR paired with its own SR -> coherent.
COHERENT_TCS = """TC-ID,Verifies,Level,Method,Tier,Parameters,Expected,Automated,Status
TC-001,SR-001;LLR-001,Unit,call add,Smoke,"a=1; b=2","Satisfies SR-001 AcceptanceCriteria",Yes,Accepted
TC-002,SR-002;LLR-002,Unit,call sub,Smoke,"a=3; b=1","Satisfies SR-002 AcceptanceCriteria",Yes,Accepted
"""


def _write_chain(root, srs, llrs, tcs):
    req = root / "docs" / "requirements"
    req.joinpath("system-requirements.csv").write_text(srs, encoding="utf-8")
    req.joinpath("low-level-requirements.csv").write_text(llrs, encoding="utf-8")
    (root / "docs" / "test" / "test-cases.csv").write_text(tcs, encoding="utf-8")
    record_ids(root)


def test_incoherent_sr_llr_pair_fails_strict_integrity(scaffold):
    make_minimal_project(scaffold)
    _write_chain(scaffold, _TWO_SRS, _TWO_LLRS, INCOHERENT_TCS)
    proc = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    report = report_of(scaffold)
    assert "TC-002" in report and "LLR-001" in report and "decomposes" in report


def test_incoherent_sr_llr_pair_fails_strict_too(scaffold):
    make_minimal_project(scaffold)
    _write_chain(scaffold, _TWO_SRS, _TWO_LLRS, INCOHERENT_TCS)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr


def test_coherent_sr_llr_pairs_pass(scaffold):
    make_minimal_project(scaffold)
    _write_chain(scaffold, _TWO_SRS, _TWO_LLRS, COHERENT_TCS)
    proc = run_py(["scripts/trace.py", "--strict", "--strict-integrity"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_triangle_findings_unit_ignores_llr_only_and_analytic():
    # A TC citing only an LLR (no SR) has no SR to contradict; not a finding.
    trace = load_script("trace")
    llrs = [{"LLR-ID": "LLR-001", "SR-Refs": "SR-001"}]
    llr_only = [{"TC-ID": "TC-001", "Verifies": "LLR-001"}]
    assert trace.triangle_findings(llr_only, llrs) == []
    # An SR paired with its own LLR is coherent; a mismatched pair is a finding.
    ok = [{"TC-ID": "TC-001", "Verifies": "SR-001;LLR-001"}]
    assert trace.triangle_findings(ok, llrs) == []
    bad = [{"TC-ID": "TC-002", "Verifies": "SR-002;LLR-001"}]
    (finding,) = trace.triangle_findings(bad, llrs)
    assert "TC-002" in finding and "LLR-001" in finding


def test_triangle_findings_unit_multi_parent_and_empty_parent():
    trace = load_script("trace")
    # An LLR with multiple SR-Refs: a TC citing ANY one of its parents is coherent
    # (set-intersection, not equality).
    multi = [{"LLR-ID": "LLR-009", "SR-Refs": "SR-001;SR-002"}]
    assert (
        trace.triangle_findings(
            [{"TC-ID": "TC-1", "Verifies": "SR-002;LLR-009"}], multi
        )
        == []
    )
    # Citing a non-parent SR alongside the multi-parent LLR is still incoherent.
    (f,) = trace.triangle_findings(
        [{"TC-ID": "TC-2", "Verifies": "SR-003;LLR-009"}], multi
    )
    assert "LLR-009" in f
    # An LLR with no SR-Refs is an orphan elsewhere; the coherence check must not
    # double-report it (the docstring's no-double-report claim).
    empty = [{"LLR-ID": "LLR-010", "SR-Refs": ""}]
    assert (
        trace.triangle_findings(
            [{"TC-ID": "TC-3", "Verifies": "SR-001;LLR-010"}], empty
        )
        == []
    )


# --- Placeholders: a fresh scaffold passes by default, fails opt-in ----------


def test_fresh_scaffold_ignores_placeholders_by_default(scaffold):
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_no_placeholders_flags_template_rows(scaffold):
    proc = run_py(["scripts/trace.py", "--strict", "--no-placeholders"], cwd=scaffold)
    assert proc.returncode == 1
    assert "placeholders=" in proc.stdout
    assert "placeholder row SR-000 still present" in report_of(scaffold)


def test_no_placeholders_reads_need_rows_never_a_comment_quoting_one(scaffold):
    # The needs template's header comment quotes `[need.SN-000]`: a mention,
    # not a row. Only the example table itself is a leftover placeholder.
    needs = scaffold / "docs" / "requirements" / "stakeholder-needs.toml"
    comment = '# An example need reads `[need.SN-000]`.\n\n[need.SN-001]\nneed = "x"\n'
    needs.write_text(comment, encoding="utf-8")
    run_py(["scripts/trace.py", "--no-placeholders"], cwd=scaffold)
    assert "SN placeholder" not in report_of(scaffold)
    needs.write_text(comment + '\n[need.SN-000]\nneed = "example"\n', encoding="utf-8")
    run_py(["scripts/trace.py", "--no-placeholders"], cwd=scaffold)
    assert "SN placeholder SN-000 still present" in report_of(scaffold)


def test_the_placeholder_sweep_reads_every_spine_tier_and_the_needs():
    # The -000 scan spans the requirement, design and test-case registries
    # and the need tables: one line per leftover example row, in that order.
    trace = load_script("trace")
    raw = {
        "SR": [{"SR-ID": "SR-000"}, {"SR-ID": "SR-001"}],
        "LLR": [{"LLR-ID": "LLR-000"}, {"LLR-ID": "LLR-001"}],
        "TC": [{"TC-ID": "TC-000"}, {"TC-ID": "TC-001"}],
    }
    needs = [{"SN-ID": "SN-000"}, {"SN-ID": "SN-001"}]
    found = trace.placeholder_sweep(raw, needs)
    assert [f.split(" still present")[0] for f in found] == [
        "SR placeholder row SR-000",
        "LLR placeholder row LLR-000",
        "TC placeholder row TC-000",
        "SN placeholder SN-000",
    ]


def test_harness_g2_fails_on_unfilled_scaffold(scaffold):
    # The key F3 behavior: you cannot claim DevStg-Tests with placeholder-only registries.
    proc = run_py(["scripts/check.py", "--gate", "DevStg-Tests"], cwd=scaffold)
    assert proc.returncode != 0
    assert "RESULT: FAIL" in proc.stdout


def test_check_flows_no_placeholders_flags_cited_000(scaffold):
    """Implements: TC-013"""
    # The scaffold's authored flow still cites SR-000/LLR-000.
    proc = run_py(["scripts/check_flows.py", "--no-placeholders"], cwd=scaffold)
    assert proc.returncode == 1
    assert "placeholder id still cited" in proc.stdout
    # Without the flag the same scaffold passes (placeholders ignored).
    proc = run_py(["scripts/check_flows.py"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr


# --- Schema: required fields + the two closed vocabularies (opt-in) ------------


def test_strict_schema_flags_empty_required_field(scaffold):
    make_minimal_project(scaffold)
    csv = sr_path(scaffold)
    csv.write_text(
        csv.read_text(encoding="utf-8").replace('"add(1,2) == 3"', '""'),
        encoding="utf-8",
    )
    # Empty AcceptanceCriteria is a structurally-fine chain, so plain trace passes.
    assert run_py(["scripts/trace.py", "--strict"], cwd=scaffold).returncode == 0
    proc = run_py(["scripts/trace.py", "--strict", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 1
    assert "empty required field AcceptanceCriteria" in report_of(scaffold)


def test_strict_schema_flags_bad_enum(scaffold):
    make_minimal_project(scaffold)
    csv = sr_path(scaffold)
    csv.write_text(
        csv.read_text(encoding="utf-8").replace(
            ",M,Test,Accepted", ",M,Testing,Accepted"
        ),
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 1
    assert "has VerificationMethod='Testing'" in report_of(scaffold)


def test_strict_schema_leaves_priority_and_status_open(scaffold):
    # The method does not close the Priority/Status vocabularies (process.md §4):
    # Priority=S and Status=Accepted must NOT be schema findings.
    make_minimal_project(scaffold)
    csv = sr_path(scaffold)
    csv.write_text(
        csv.read_text(encoding="utf-8").replace(",M,Test,Accepted", ",S,Test,Accepted"),
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def tc_path(root):
    return root / "docs" / "test" / "test-cases.csv"


def test_strict_schema_requires_evidence_on_automated_yes(scaffold):
    # Thread 51 (operator-ruled 2026-07-09): a TC claiming Automated=Yes with no
    # cited Evidence is a soft false-pass -> a --strict-schema (DevStg-Impl) finding.
    # Plain --strict keeps passing (the chain is structurally fine).
    make_minimal_project(scaffold)
    csv = tc_path(scaffold)
    csv.write_text(
        csv.read_text(encoding="utf-8").replace(
            ",Yes,tests/test_demo.py::test_add_sr001,", ",Yes,,"
        ),
        encoding="utf-8",
    )
    assert run_py(["scripts/trace.py", "--strict"], cwd=scaffold).returncode == 0
    proc = run_py(["scripts/trace.py", "--strict", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 1
    assert "Automated=Yes but cites no Evidence" in report_of(scaffold)


def test_strict_schema_evidence_optional_when_not_automated(scaffold):
    # The rule is conditional on the claim: an Automated=No row (a manual
    # procedure whose record may live elsewhere) may leave Evidence empty.
    make_minimal_project(scaffold)
    csv = tc_path(scaffold)
    csv.write_text(
        csv.read_text(encoding="utf-8").replace(
            ",Yes,tests/test_demo.py::test_add_sr001,", ",No,,"
        ),
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_strict_schema_flags_legacy_tc_header_without_evidence(scaffold):
    # A pre-Thread-51 CSV has no Evidence column at all: its Automated=Yes rows
    # read as empty and are flagged the same way at DevStg-Impl — the deliberate
    # migration nudge (ADOPTING section 6 adds the column). Below DevStg-Impl (no
    # --strict-schema) the legacy file keeps passing untouched.
    make_minimal_project(scaffold)
    tc_path(scaffold).write_text(
        "TC-ID,Verifies,Level,Method,Tier,Parameters,Expected,Automated,Status\n"
        'TC-001,SR-001;LLR-001,Unit,call add,Smoke,"a=1; b=2",'
        '"Satisfies SR-001 AcceptanceCriteria",Yes,Accepted\n',
        encoding="utf-8",
    )
    assert run_py(["scripts/trace.py", "--strict"], cwd=scaffold).returncode == 0
    proc = run_py(["scripts/trace.py", "--strict", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 1
    assert "Automated=Yes but cites no Evidence" in report_of(scaffold)


def test_strict_schema_judges_the_real_rows_and_the_tier_vocabulary(scaffold):
    # An example row's own cells are not validated: an empty required field
    # and an unknown verification method on SR-000 leave the run passing.
    make_minimal_project(scaffold)
    sr = sr_path(scaffold)
    sr.write_text(
        sr.read_text(encoding="utf-8")
        + 'SR-000,Example,SN-001,"The system shall x.","r.","",,M,Testing,Accepted\n',
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    # The Tier cell is a closed vocabulary, judged like the verification method.
    tc = tc_path(scaffold)
    tc.write_text(
        tc.read_text(encoding="utf-8").replace(
            ",call add and assert the sum,Smoke,",
            ",call add and assert the sum,Nightly,",
        ),
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict", "--strict-schema"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    report = report_of(scaffold)
    assert "TC TC-001 has Tier='Nightly'" in report
    assert "SR SR-000 has" not in report


# --- Harness wiring -----------------------------------------------------------


def test_harness_wires_new_flags():
    check = load_script("check")

    def cmd_of(plan, name):
        return next(s[2] for s in plan if s[0] == name)

    g2 = check.steps(80, "full", "DevStg-Tests")
    allg = check.steps(80, "full", "all")
    # --no-placeholders is on from DevStg-Tests; --strict-schema is DevStg-Impl/all only.
    assert "--no-placeholders" in cmd_of(g2, "traceability")
    assert "--strict-schema" not in cmd_of(g2, "traceability")
    assert "--strict-schema" in cmd_of(allg, "traceability")
    assert "--no-placeholders" in cmd_of(g2, "design-flows")


def test_strict_parse_cli_fails_only_with_flag(scaffold):
    """Implements: TC-023"""
    # A syntax-broken module: bake the PARSE ERROR text in first so --check alone
    # sees the map as up to date, then show --strict-parse still fails (F5).
    # The CLI is opt-in since WI-455 (no scaffolded docs/architecture.md), so
    # the test supplies the routed --doc target itself, as an adopter routing
    # the map into an agent file would.
    doc = scaffold / "docs" / "code-map.md"
    doc.write_text(
        "# Map\n<!-- BEGIN GENERATED MODULE MAP -->\n"
        "<!-- END GENERATED MODULE MAP -->\n",
        encoding="utf-8",
    )
    (scaffold / "src" / "broken.py").write_text("def x(:\n", encoding="utf-8")
    run_py(["scripts/gen_arch_map.py", "--doc", "docs/code-map.md"], cwd=scaffold)
    ok = run_py(
        ["scripts/gen_arch_map.py", "--doc", "docs/code-map.md", "--check"],
        cwd=scaffold,
    )
    assert ok.returncode == 0, ok.stdout + ok.stderr
    strict = run_py(
        [
            "scripts/gen_arch_map.py",
            "--doc",
            "docs/code-map.md",
            "--check",
            "--strict-parse",
        ],
        cwd=scaffold,
    )
    assert strict.returncode == 1
    assert "failed to parse" in strict.stderr
