"""The checker census: its one table, and the checks on it that need no process.

LLR-516 holds every checker the kit ships to two parts of IF-144's reporting
protocol: an advisory finding leaves the exit code at 0 unless the checker's
strict flag promotes it, and an absent optional input exits 0 and is named.
The population is every `check_*.py` at the top of the shipped scripts
directory, and the traceability check. This module holds the census's table,
one entry per checker, and the in-process checks over it: the population
found afresh equals the table both ways (deny by default, so a new checker
joins by adding its case), every checker is classified for both parts, each
carve-out is one the design row states, and the population is the count
IF-144's notes give. The traceability check labels three of its classes by
the flags that promote them; their table is here too, with the check that
each is a class the design row names and the rule's in-process pin. The
driven half, every case run as the harness runs the checker, is
`test_checker_census_driven.py` (full tier), which imports the tables from
here.

Implements: TC-613
"""

import os
import re
import sys
import tomllib
from pathlib import Path
from typing import NamedTuple

from conftest import KIT, ROOT, SCRIPTS, load_script, wi_row, write_wi_registry

# A token a checker prints on a finding that fails its run (`FINDING` is the
# traceability check's, in `FINDING (<class>)`). An exit-0 run that prints one
# says "failure" while passing.
FAILURE_LABEL = re.compile(r"\b(?:FAIL|ERROR|FINDING)\b")


def shipped_checkers(scripts):
    """The checkers in a scripts directory: each `check_*.py` at its top level
    (the kit runs its scripts from there, and none lives below it), and the
    traceability check by name."""
    return frozenset(p.stem for p in Path(scripts).glob("check_*.py")) | {"trace"}


# --- trees a case plants ------------------------------------------------------

WATERMARK = (KIT / "id-watermark.template").read_text(encoding="utf-8")

# Six nested branches: cognitive 1 + 2 + ... + 6 = 21, over the threshold 15.
BUSY = (
    "def busy(a):\n"
    + "".join("    " * (i + 1) + "if a > {}:\n".format(i) for i in range(6))
    + "    " * 7
    + "return 1\n    return 0\n"
)
DUPLICATE_BODY = (
    "    x = a + 1\n    y = x * 2\n    z = y - 3\n    w = z / 4\n    return w\n"
)

NEEDS = """[need.SN-001]
need = "An operator can tell what the system did with their request."
why = "A silent system is indistinguishable from a broken one."
priority = "M"
acceptance = "The operator names the outcome from what the system shows."
stakeholder_refs = ["STK-001"]
status = "Accepted"

[stakeholder.STK-001]
name = "Operator"
description = "Runs the system and owns what it shows."
party = "EXT-001"
status = "Accepted"
"""
FRAME = """[entity.EXT-001]
name = "Operator"
class = "operational"
description = "The person running the system."
status = "Accepted"

[boundary.B-01]
entity = "EXT-001"
direction = "out"
carries = "the outcome shown to the operator"
system = "operation"
status = "Accepted"
"""
UNARGUED_REQUIREMENT = """[requirement.SR-001]
title = "Shows the outcome"
sn_refs = ["SN-001"]
boundary_refs = ["B-01"]
requirement = "The system shall show the outcome."
status = "Accepted"
"""
BUDGETS = (
    "PB-ID,Metric,Refs,Budget,Unit,Tolerance,Direction,Tier,Gate,Owner,Notes\n"
    "PB-001,size,SR-001,10,KB,10%,lower-better,Full,warn,Integration,warn-gated\n"
)


def queued_item_with_a_dangling_spec(root):
    """One queued work item whose spec reference names no file."""
    write_wi_registry(root, [wi_row("WI-001", status="queued")])


def plant(root, files):
    """Write `files` (a relative path to text map, or a callable) under `root`."""
    if callable(files):
        files(root)
        return
    for rel, text in files.items():
        path = Path(root) / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")


# --- the table ----------------------------------------------------------------


class Advisory(NamedTuple):
    """One planted advisory finding: the tree, the default run, a fragment of
    the finding's line, and the strict run with the exit code it must give
    (None: the checker's severity is a project's declaration, not a flag)."""

    files: object
    plain: list
    finding: str
    strict: list = None
    strict_exit: int = 1


class CarveOut(NamedTuple):
    """An input or mode the checker argues is not optional: the phrase LLR-516
    states it by, and the runs on an empty tree with their exit code and the
    phrase each prints."""

    stated: str
    runs: list


# The assumption gate's four steps, each with the registries it reads in the
# order its absence line names them; on the empty tree it names every one.
GATE_READS = {
    "assumption-gate": (
        "docs/requirements/stakeholder-needs.toml",
        "docs/requirements/system-requirements.toml",
        "docs/requirements/external.toml",
        "docs/requirements/assumptions.toml",
    ),
    "crossing-allocation": (
        "docs/requirements/system-requirements.toml",
        "docs/requirements/external.toml",
        "docs/requirements/assumptions.toml",
    ),
    "interface-allocation": (
        "docs/requirements/system-requirements.toml",
        "docs/requirements/low-level-requirements.toml",
        "docs/test/test-cases.toml",
        "docs/requirements/interfaces.toml",
    ),
    "assumption-evidence": (
        "docs/requirements/stakeholder-needs.toml",
        "docs/requirements/system-requirements.toml",
        "docs/test/test-cases.toml",
        "docs/requirements/assumptions.toml",
        "docs/test/observations/",
    ),
}
DOCS_STEP = ["--ignore", "docs/test/report.md", "--ignore", "docs/work/*"]
DOCS_STEP += [
    "--ignore",
    "docs/archive/work/*",
    "--ignore",
    "docs/handbacks/*",
    "--stale",
]
# check.py's traceability step: these flags from its first rung, then from the
# Impl rung on (which is every rung it runs at) the two it adds. Its `--phase`
# under phased delivery only narrows the rows read, so no run adds it.
TRACE_STEP = ["--strict", "--no-placeholders", "--html"]
TRACE_STEP_IMPL = TRACE_STEP + ["--require-verified", "--strict-schema"]
# Every argument set the traceability check runs with: check.py's
# traceability step (both sets above) and its registry-integrity step, then
# the forms the kit's documents give: the bare run (ADOPTING.md), the
# registry-hygiene skill's rung ladder (its last form is the Impl set without
# the report-only HTML flag), the schema flag alone and the HTML map
# (PROCESS.md).
TRACE_RUNS = (
    TRACE_STEP,
    TRACE_STEP_IMPL,
    ["--strict-integrity"],
    [],
    ["--strict"],
    ["--strict", "--no-placeholders"],
    ["--strict-schema"],
    ["--html"],
)

# The traceability check's classes a strict flag promotes, each planted alone
# on a tree holding no other gate-level finding, so a run's exit is the
# class's own. The two requirement trees hold one accepted requirement,
# verified by inspection, and a drafted test case naming it, so neither
# orphan rule fires.
TRACE_SR = (
    '[requirement.SR-001]\ntitle = "{}"\nrequirement = "{}"\n'
    'verification_method = "Inspection"\nstatus = "Accepted"\n'
)
TRACE_TC = (
    '[test.TC-001]\nverifies = ["SR-001"]\nlevel = "Unit"\nmethod = "Run it."\n'
    'tier = "Smoke"\nexpected = "It adds."\nautomated = "Yes"\nstatus = "Drafted"\n'
)
TWO_SHALLS = "The system shall add. The system shall subtract."
# One act-ledger entry, sound but for its number.
BAD_ACT = (
    '[[act]]\nseq = 0\ndate = "2026-01-01"\naccepted = []\nreaccepted = []\n'
    'copied = ["docs/requirements/system-requirements.toml"]\nkept = []\n'
)


def requirement_tree(title, requirement):
    """The watermark covering SR-001 and TC-001, the requirement and its case."""
    return {
        "docs/id-watermark": re.sub(r"(?m)^(SR|TC) = 0$", r"\1 = 1", WATERMARK),
        "docs/requirements/system-requirements.toml": TRACE_SR.format(
            title, requirement
        ),
        "docs/test/test-cases.toml": TRACE_TC,
    }


class Promoted(NamedTuple):
    """One class the traceability check's strict flags promote: its planted
    tree, a fragment of its finding's line, the flags that promote it (the
    composition its exit code reads), and the label its finding's one line
    carries when one of them is passed (otherwise the advisory label)."""

    files: dict
    fragment: str
    flags: frozenset
    gated: str


TRACE_PROMOTED = {
    "requirement form": Promoted(
        requirement_tree("Adds and subtracts", TWO_SHALLS),
        "Requirement carries 2 'shall'",
        frozenset({"--strict"}),
        "FINDING (requirement form)",
    ),
    "spine stand-alone": Promoted(
        requirement_tree("Adds (WI-001)", "The system shall add."),
        "Title cites 'WI-001'",
        frozenset({"--strict"}),
        "FINDING (spine stand-alone)",
    ),
    # An acceptance-record finding counts in the integrity class too, so both
    # strict flags promote it; it still prints once, under its own class.
    "acceptance record": Promoted(
        {
            "docs/id-watermark": WATERMARK,
            "docs/archive/last_accepted/acts.toml": BAD_ACT,
        },
        "act entry 1",
        frozenset({"--strict", "--strict-integrity"}),
        "FINDING (acceptance record)",
    ),
}
# The three together: the advisory case's tree.
ALL_PROMOTED = requirement_tree("Adds and subtracts (WI-001)", TWO_SHALLS) | {
    "docs/archive/last_accepted/acts.toml": BAD_ACT
}


def labels_on(out, fragment):
    """The label (the line's text before its first `: `) of each line of
    `out` that carries `fragment`, in order: one entry per line, so a finding
    printed twice shows twice."""
    return [line.split(": ", 1)[0] for line in out.splitlines() if fragment in line]


# Part 4: the tree with no optional input, and each run the harness makes (its
# built-in step's arguments, else the step the kit documents) with the phrase
# naming what is absent. A step whose arguments change with the rung, the tier
# or the documented form carries one run per argument set. The source of each
# command line is in its comment.
ABSENT = {
    # check.py: one step per gate question, each naming the registries it reads.
    "check_assumption_gate": (
        {},
        [
            (
                ["--root", ".", "--step", step],
                "{}: absent, read as empty: {}".format(step, ", ".join(reads)),
            )
            for step, reads in GATE_READS.items()
        ],
    ),
    # its documented [step:complexity], and its default (warn) mode; the tree
    # holds source but no baseline.
    "check_complexity": (
        {"tests/busy.py": BUSY},
        [
            (argv, "no baseline at docs/complexity-baseline")
            for argv in (["--root", ".", "--mode", "enforce"], ["--root", "."])
        ],
    ),
    # its documented run (README.md's kit-contents row; no step runs it), plain
    # and strict; the tree holds Python but no declaration.
    "check_imports": (
        {"a.py": "import json\n"},
        [
            (argv, "no declaration at")
            for argv in (["--root", "."], ["--root", ".", "--strict"])
        ],
    ),
    # stack.ini.template's [step:module-coverage], at a measuring tier and at
    # the tier it skips.
    "check_coverage": (
        {},
        [
            (
                ["--tier", tier, "--skip-tiers", "smoke"],
                "no per-module coverage floors declared",
            )
            for tier in ("full", "smoke")
        ],
    ),
    # stack.ini.template's [step:doc-refs], and the run without its strict
    # flag the template says to triage with first.
    "check_doc_refs": (
        {},
        [
            (argv, "no symbol inventory")
            for argv in (["--root", ".", "--strict"], ["--root", "."])
        ],
    ),
    # check.py's doc-navigability step, and the coordinator recipes' plain and
    # orphan-gating runs.
    "check_docs": (
        {},
        [
            (argv, "no Markdown docs found")
            for argv in (
                DOCS_STEP,
                ["--root", "."],
                ["--root", ".", "--strict-orphans"],
            )
        ],
    ),
    # its documented [step:dupes-census], and the finder's report run, whose
    # two declared files are its optional inputs.
    "check_duplicates": (
        {},
        [
            (["--root", ".", "--census"], "no project-trajectory/scripts/ here"),
            (["--root", "."], "no rules file at docs/duplicates-rules.toml"),
            (["--root", "."], "no reviewed file at docs/duplicates-reviewed.toml"),
        ],
    ),
    # its documented [step:figures], and the warn-first run it gates from.
    "check_figures": (
        {},
        [
            (argv, "no declared figures")
            for argv in (["--root", ".", "--strict"], ["--root", "."])
        ],
    ),
    # check.py's need-form step.
    "check_need_form": ({}, [(["--root", "."], "0 need cell(s)")]),
    # check.py's perf-budgets step, at each tier it threads through.
    "check_perf": (
        {},
        [
            (["--tier", tier], "no performance budgets to compare")
            for tier in ("smoke", "full", "release", "all")
        ],
    ),
    # check.py's privacy step, and the author and commit-message modes the
    # options document: the armed layers, or the off setting, name the privacy
    # layer's absence. The message file is the mode's own argument.
    "check_privacy": (
        {"COMMIT_EDITMSG": "A subject line\n\nA body.\n"},
        [
            (["--repo"], "secrets floor"),
            (["--author"], "privacy check off"),
            (["--message", "COMMIT_EDITMSG"], "secrets floor"),
        ],
    ),
    # stack.ini.template's [step:readability].
    "check_readability": ({}, [(["--root", "."], "nothing is measured")]),
    # check.py's documented [step:no-stubs], gating and (its flag dropped) warning.
    "check_stubs": (
        {},
        [(argv, "no source directory at src") for argv in (["--strict"], [])],
    ),
    # check.py's test-first step.
    "check_test_first": ({}, [(["--src", "src"], "history unreadable")]),
    # check.py's trajectory step below the Impl rung, then at and above it.
    "check_trajectory": (
        {},
        [(argv, "vacuously clean") for argv in ([], ["--strict"])],
    ),
    # no step ships; its usage's default and strict runs.
    "check_vendored": (
        {},
        [
            (argv, "no manifest at docs/guardrails/UPSTREAM")
            for argv in (["--root", "."], ["--root", ".", "--strict"])
        ],
    ),
    # check.py's vocabulary step below the Impl rung, then at and above it.
    "check_vocab": (
        {},
        [
            (argv, "0 live authored file(s)")
            for argv in (["--root", "."], ["--root", ".", "--strict"])
        ],
    ),
    # Every argument set it runs with (TRACE_RUNS). The scaffold writes the id
    # watermark (carve-out), so the tree holds it. The line naming the absent
    # history is its advisory class no flag promotes, so each strict run
    # exiting 0 here is that class staying advisory under the flag.
    "trace": (
        {"docs/id-watermark": WATERMARK},
        [(argv, "no committed docs/id-watermark") for argv in TRACE_RUNS],
    ),
}

# Part 3: one planted finding of each advisory class.
ADVISORY = {
    # The setting that makes the class gate-level is its declared severity.
    "check_assumption_gate": Advisory(
        {
            "docs/requirements/stakeholder-needs.toml": NEEDS,
            "docs/requirements/external.toml": FRAME,
            "docs/requirements/system-requirements.toml": UNARGUED_REQUIREMENT,
        },
        ["--root", ".", "--step", "assumption-gate"],
        "SR-001",
    ),
    "check_complexity": Advisory(
        {
            "tests/busy.py": BUSY,
            "docs/complexity-baseline": "tests/busy.py\tbusy\t16\t9\n",
        },
        ["--root", "."],
        "tests/busy.py::busy",
        ["--root", ".", "--mode", "enforce"],
    ),
    "check_imports": Advisory(
        {"a.py": "import b\n", "b.py": "import a\n"},
        ["--root", "."],
        "CYCLE: a.py -> b.py -> a.py",
        ["--root", ".", "--strict"],
    ),
    "check_doc_refs": Advisory(
        {"README.md": "See `docs/missing.md` for more.\n"},
        ["--root", "."],
        "docs/missing.md",
        ["--root", ".", "--strict"],
    ),
    "check_docs": Advisory(
        {"README.md": "PROJECT-VISION: a thing.\n", "docs/orphan.md": "# Orphan\n"},
        ["--root", "."],
        "docs/orphan.md",
        ["--root", ".", "--strict-orphans"],
    ),
    "check_duplicates": Advisory(
        {
            "project-trajectory/scripts/twins.py": "def f(a):\n"
            + DUPLICATE_BODY
            + "\n\ndef g(a):\n"
            + DUPLICATE_BODY
        },
        ["--root", "."],
        "identical: project-trajectory/scripts/twins.py::f",
        ["--root", ".", "--strict"],
        0,  # its strict flag is declared to change nothing
    ),
    "check_figures": Advisory(
        {"README.md": 'Total 5 <!-- fig: cmd="ls" -->\n'},
        ["--root", "."],
        "README.md:1",
        ["--root", ".", "--strict"],
    ),
    "check_need_form": Advisory(
        {
            "docs/requirements/stakeholder-needs.toml": '[need.SN-001]\nneed = "Read '
            'docs/status.md daily."\nwhy = "x"\npriority = "M"\nacceptance = "x"\n'
            'status = "Accepted"\n'
        },
        ["--root", "."],
        "SN-001",
        ["--root", ".", "--strict"],
    ),
    # A row's gate cell is its declared severity.
    "check_perf": Advisory(
        {
            "docs/requirements/performance-budgets.csv": BUDGETS,
            "docs/test/perf-metrics.json": '{"PB-001": 50}\n',
        },
        ["--tier", "full"],
        "PB-001",
    ),
    # The gating list is the declared severity; an unknown measure needs no git.
    "check_readability": Advisory(
        {"docs/stack.ini": "[readability]\nmeasures = nosuchmeasure\ngating =\n"},
        ["--root", "."],
        "nosuchmeasure",
    ),
    "check_stubs": Advisory(
        {"src/stubbed.py": "def f():\n    raise NotImplementedError\n"},
        [],
        "src/stubbed.py:1",
        ["--strict"],
    ),
    # Its unreadable-history warning needs no history.
    "check_test_first": Advisory(
        {}, ["--src", "src"], "history unreadable", ["--src", "src", "--strict"]
    ),
    "check_trajectory": Advisory(
        queued_item_with_a_dangling_spec, [], "R-E WI-001", ["--strict"]
    ),
    "check_vendored": Advisory(
        {
            "docs/guardrails/UPSTREAM": "base = https://example.invalid/x\ndocs/guardrails/core.md = CLAUDE.md\n"
        },
        ["--root", "."],
        "docs/guardrails/core.md",
        ["--root", ".", "--strict"],
    ),
    "check_vocab": Advisory(
        {"docs/notes.md": "We clear Dev" + "Bar-Reqs next.\n"},
        ["--root", "."],
        "docs/notes.md:1",
        ["--root", ".", "--strict"],
    ),
    # One finding of each class its strict flags promote (TRACE_PROMOTED). Its
    # class no flag promotes is the line its absent-input case names.
    "trace": Advisory(ALL_PROMOTED, [], "Requirement carries 2 'shall'", ["--strict"]),
}

# Every finding fails; an absence is a skip.
NO_ADVISORY_CLASS = frozenset({"check_coverage", "check_flows", "check_privacy"})

CARVE_OUTS = {
    "check_flows": CarveOut(
        "the runtime-flows check's document",
        [
            (argv, 1, "runtime-flows.md does not exist")
            for argv in (["--no-placeholders"], [])
        ],
    ),
    "trace": CarveOut(
        "the traceability check's id watermark",
        [
            ([], 0, "integrity=1"),
            (["--strict"], 1, "docs/id-watermark is missing"),
            (TRACE_STEP_IMPL, 1, "docs/id-watermark is missing"),
            (["--strict-integrity"], 1, "docs/id-watermark is missing"),
        ],
    ),
    "check_privacy": CarveOut(
        "the privacy scan's staged-diff and commit-range modes",
        [
            ([], 2, "git diff --cached failed"),
            (["--range", "HEAD~1..HEAD"], 2, "git log failed for range"),
        ],
    ),
}


def census_keys():
    """Every checker the table names."""
    return (
        frozenset(ABSENT)
        | frozenset(ADVISORY)
        | frozenset(CARVE_OUTS)
        | NO_ADVISORY_CLASS
    )


def uncovered(found):
    """Found checkers the census holds no case for, and cases for no checker."""
    return sorted(found - census_keys()), sorted(census_keys() - found)


def _row(registry, table, rid):
    with open(ROOT / "docs" / registry, "rb") as handle:
        return tomllib.load(handle)[table][rid]


# --- the checks ---------------------------------------------------------------


def test_every_shipped_checker_has_a_census_case_and_every_case_a_checker():
    found = shipped_checkers(SCRIPTS)
    missing, stale = uncovered(found)
    assert missing == [], (
        "no census case for {}: add its absent-input run (or carve-out) and its "
        "advisory plant (or NO_ADVISORY_CLASS entry)".format(missing)
    )
    assert stale == [], "census cases for no shipped checker: {}".format(stale)
    # IF-144's notes count the checkers it covers; the census holds the count.
    stated = re.search(
        r"Covers (\d+) shipped checkers",
        _row("requirements/interfaces.toml", "interface", "IF-144")["notes"],
    )
    assert stated and int(stated.group(1)) == len(found), (len(found), stated)


def test_a_checker_without_a_census_case_fails_the_census(tmp_path):
    (tmp_path / "check_extra.py").write_text("", encoding="utf-8")
    (tmp_path / "helper.py").write_text("", encoding="utf-8")
    missing, _ = uncovered(shipped_checkers(tmp_path))
    assert missing == ["check_extra"]


def test_every_case_classifies_its_checker_for_both_parts():
    for name in census_keys():
        assert name in ABSENT or name in CARVE_OUTS, name
        assert (name in ADVISORY) != (name in NO_ADVISORY_CLASS), name
    assert len(CARVE_OUTS) == 3


def test_the_carve_outs_are_the_ones_the_design_row_states():
    detail = _row("requirements/low-level-requirements.toml", "design", "LLR-516")[
        "detail"
    ]
    for name, case in CARVE_OUTS.items():
        assert case.stated in detail, (name, case.stated)


def test_the_promoted_classes_are_the_ones_the_design_row_states():
    detail = _row("requirements/low-level-requirements.toml", "design", "LLR-516")[
        "detail"
    ]
    for name in TRACE_PROMOTED:
        assert name in detail, name


def _exit_of(main):
    """The exit code `main` ends with: 0 when it returns."""
    try:
        main()
    except SystemExit as exc:
        return exc.code
    return 0


def test_the_traceability_check_labels_by_flag_in_process(
    tmp_path, monkeypatch, capsys
):
    """The driven class-by-flag rule's in-process pin: the three classes
    together, at the default severity and under each strict flag, through the
    check's own entry point with git discovery fenced at the tree."""
    trace = load_script("trace")
    root = tmp_path / "tree"
    plant(root, ALL_PROMOTED)
    for name in [k for k in os.environ if k.startswith("GIT_")]:
        monkeypatch.delenv(name)
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path))
    for argv, code in (([], 0), (["--strict-integrity"], 1), (["--strict"], 1)):
        monkeypatch.setattr(sys, "argv", ["trace.py", "--root", str(root), *argv])
        got = _exit_of(trace.main)
        out = capsys.readouterr().out
        for name, case in TRACE_PROMOTED.items():
            want = [case.gated if case.flags & set(argv) else "WARNING (advisory)"]
            assert labels_on(out, case.fragment) == want, (argv, name, out)
        assert got == code, (argv, out)
