#!/usr/bin/env python3
"""check_assumption_gate.py — the assumption gate's four check steps.

    python scripts/check_assumption_gate.py --step <step> [--root .]

WHAT IT GATES. A requirement states what the system does at its own boundary;
the claim about the world that carries it to a stakeholder's need is an
assumption row it cites, or a `Coincident` waiver saying its own specification
is the outcome. The traceability check REPORTS where that argument is missing.
With `docs/process.toml` `[checks] assumption_gate = true`, these steps FAIL
on it instead, each at the rung where the question can first be answered
honestly (`check.py` places them):

  assumption-gate       DevStg-Boundary  each requirement not recorded
                                          coincident cites accepted, active
                                          assumptions that reach its
                                          stakeholders (SR-205)
  crossing-allocation   DevStg-Boundary  each interface-form requirement's
                                          crossings are coincident or bridged
                                          by a cited assumption landing on
                                          them (SR-212's Boundary arm)
  interface-allocation  DevStg-Arch      each interface-form requirement is
                                          reached by a boundary interface, and
                                          each reaching one is coincident or
                                          bridged by a cited assumption
                                          (SR-212's Arch arm)
  assumption-evidence   DevStg-Release   no relied-on assumption is
                                          falsified unless an accepted risk
                                          that has not reopened covers it
                                          (SR-206); no result is asked for

WHY OFF MEANS ADVISORY, NOT SILENT. With the setting absent or off the step
prints the same findings as advisories and passes, so a project weighing the
gate sees exactly what turning it on would fail before it does. One exception:
while no stakeholder is accepted with a party, reach cannot be judged, so the
`assumption-gate` step prints its reach-caused advisories as one line with
their count; every other advisory is still listed.

WHY IT NAMES WHAT IS ABSENT. An absent registry is read as holding no row, so a
step run on a tree lacking what it reads finds nothing, and "nothing to check"
would print as "nothing wrong". So before its summary line a step names each
input it reads that the tree lacks (`READS`, beside `step_findings`): a
registry no file of which exists under any carrier, or the observation
records' directory. The line is no finding: it is not counted and never sets
the exit code, and a tree holding every input a step reads prints as before.

WHAT IT NEVER TOUCHES. The findings are the step's alone: the derived stage
never reads them and its single release producer stays the harness evidence
verdict (spine map D16). The rules are `assumption_rules.py`'s, pure; this
module reads the registries, the observation records and the acceptance acts
once, and hands them in. The release step keeps its name,
`assumption-evidence`, for the projects already running it, though an
assumption carries no evidence level (operator ruling 2026-10-02).

Implements: SR-205, SR-206, SR-212, LLR-242, LLR-243, LLR-244

Component: CMP-007

Contracts: IF-230 — the seam this module declares (process.md §8; row of record
in docs/requirements/interfaces.toml).

Contract IF-230: the assumption gate's steps, as a command.
    `check_assumption_gate.py --step <STEPS member> [--root <dir>]` prints one
    line per finding, `FAIL: <finding>` with the gate on (`[checks]
    assumption_gate = true`) or `ADVISORY: <finding>` otherwise (the
    `assumption-gate` step's reach-caused advisories become one `ADVISORY:`
    count line while no stakeholder is agreed), then, when the tree lacks an
    input the step reads (`READS`), one unlabelled line `<step>: absent, read
    as empty: <name>, ...` naming each, in `INPUTS` order, which is no finding
    and never sets the exit code, then a summary line naming the step, and
    exits 1 when a finding FAILS, else 0. It reads
    the registries under `<root>/docs`, and for `assumption-evidence` the
    observation records and the acceptance acts accepting risks; it writes
    nothing. `check.py` runs it as the built-in steps of the same names.

Python 3.11+, stdlib only; Windows + POSIX.
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import arch_inputs  # noqa: E402
import arch_interfaces  # noqa: E402
import assumption_rules as rules  # noqa: E402
import record_observation  # noqa: E402
import spine_carrier  # noqa: E402
import trace  # noqa: E402
from kitlib import config as kitconfig  # noqa: E402
from kitlib import observation as kitobservation  # noqa: E402

# The four steps, in ladder order; `check.py` names each a built-in step.
# Implements: SR-205, LLR-242
STEPS = (
    "assumption-gate",
    "crossing-allocation",
    "interface-allocation",
    "assumption-evidence",
)


def _evidence_findings(root, reg):
    """SR-206's findings: each accepted risk's reading, read once, then the
    standing of each relied-on assumption judged. Read whatever the frame
    declares: SR-206 exempts no project from the release gate.
    """
    ev = record_observation.evidence_inputs(root, reg.das, reg.bifs, framed=True)
    risks = {
        d["DA-ID"]: rules.accepted_risk_state(
            d, ev["views"].get(d["DA-ID"]), reg.sn_needs, reg.tcs, ev["records"]
        )
        for d in reg.das
    }
    return rules.release_gate_findings(reg.das, reg.srs, risks)


# Every input a step reads, in the order its absence line names them (the
# spine tiers in spine order, the off-spine registries, then the observation
# records): the name printed and the carrier suffix sets its tiers are read
# under, exactly as the loader resolves them (the needs file's needs under
# `.toml` or `.md`, its stakeholders under `.toml` or `.csv`); None marks the
# records' directory.
INPUTS = {
    "needs": (
        "docs/requirements/stakeholder-needs.toml",
        (spine_carrier.NEED_CARRIERS, spine_carrier.CARRIERS),
    ),
    "requirements": (
        "docs/requirements/system-requirements.toml",
        (spine_carrier.CARRIERS,),
    ),
    "design rows": (
        "docs/requirements/low-level-requirements.toml",
        (spine_carrier.CARRIERS,),
    ),
    "test cases": ("docs/test/test-cases.toml", (spine_carrier.CARRIERS,)),
    "frame": ("docs/requirements/external.toml", (spine_carrier.CARRIERS,)),
    "assumptions": ("docs/requirements/assumptions.toml", (spine_carrier.CARRIERS,)),
    "interfaces": ("docs/requirements/interfaces.toml", (spine_carrier.CARRIERS,)),
    "observation records": (kitobservation.OBSERVATIONS_DIR + "/", None),
}

# The inputs each step reads: the files whose rows `step_findings`, directly
# below, hands that step's rule. Keep the two together. The release step is
# handed the frame's crossings, but `_evidence_findings` reads as framed
# whatever they are, so it reads no frame.
READS = {
    "assumption-gate": frozenset({"needs", "requirements", "frame", "assumptions"}),
    "crossing-allocation": frozenset({"requirements", "frame", "assumptions"}),
    "interface-allocation": frozenset(
        {"requirements", "design rows", "test cases", "interfaces"}
    ),
    "assumption-evidence": frozenset(
        {"needs", "requirements", "test cases", "assumptions", "observation records"}
    ),
}


def step_findings(root, step, reg):
    """The findings `step` reports for the project at `root`, over `reg`, its
    registries as `trace.load_registries` reads them.

    Implements: SR-205, SR-206, SR-212, LLR-242, LLR-243, LLR-244
    """
    if step == "assumption-gate":
        reach = rules.reach_gaps(
            reg.das, reg.srs, reg.sn_needs, reg.stks, reg.exts, reg.bifs, reg.surs
        )
        return rules.boundary_gate_findings(
            reg.srs, reg.das, reg.surs, reach, bool(reg.bifs)
        )
    if step == "crossing-allocation":
        return rules.crossing_gate_findings(reg.srs, reg.das, reg.bifs)
    if step == "interface-allocation":
        return rules.interface_form_gate_findings(
            reg.srs,
            reg.ifs,
            reg.llrs,
            arch_interfaces.contract_homes(Path(root)),
            arch_inputs.implements_index(Path(root)),
            reg.tcs,
        )
    return _evidence_findings(root, reg)


def absent_inputs(root, step):
    """The names of the inputs `step` reads that the tree at `root` lacks, in
    `INPUTS` order: a registry no file of which exists under any carrier its
    tiers are read from (one present but holding no row is not lacking), and
    the observation records when their directory does not exist. Read from the
    file system alone, after the load, so it changes no finding.

    Implements: SR-006, LLR-516
    """
    root = Path(root)
    return [
        name
        for key, (name, carriers) in INPUTS.items()
        if key in READS[step] and not _present(root / name, carriers)
    ]


def _present(path, carriers):
    """Whether the input at `path` exists: the directory, for `carriers` None,
    else a file under one of the suffix sets, each resolved as the loader
    resolves it (so no state the load accepted is refused here)."""
    if carriers is None:
        return path.is_dir()
    return any(spine_carrier.resolve(path, s) is not None for s in carriers)


def _fold_reach_caused(findings, reg):
    """The `assumption-gate` advisories with only the reach-caused ones passed
    through `held_until_agreed`; every other finding stays listed. A line is
    reach-caused when the same judgement with an empty reach map lacks it."""
    plain = set(
        rules.boundary_gate_findings(reg.srs, reg.das, reg.surs, {}, bool(reg.bifs))
    )
    caused = [line for line in findings if line not in plain]
    folded = rules.held_until_agreed(caused, reg.stks, "reach finding(s)")
    if folded == caused:
        return findings
    return [line for line in findings if line in plain] + folded


def main(argv=None):
    """The command: judge one step and print it as failures or advisories.

    Implements: SR-205, LLR-242
    """
    kitconfig.utf8_console()
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("--step", required=True, choices=STEPS, help="the step to run")
    ap.add_argument("--root", default=".", help="repo root (default: .)")
    args = ap.parse_args(argv)
    root = Path(args.root)
    enabled = kitconfig.assumption_gate_enabled(root / "docs")
    reg = trace.load_registries(root / "docs")
    findings = step_findings(root, args.step, reg)
    kind = "FAIL" if enabled else "ADVISORY"
    shown = findings
    # Advisories only: with no stakeholder agreed, one count line stands in for
    # the reach-caused ones. A failure is never folded.
    if not enabled and args.step == "assumption-gate":
        shown = _fold_reach_caused(findings, reg)
    for line in shown:
        print("{}: {}".format(kind, line))
    absent = absent_inputs(root, args.step)
    if absent:
        print("{}: absent, read as empty: {}".format(args.step, ", ".join(absent)))
    print(
        "{}: {} finding(s), the assumption gate is {}{}".format(
            args.step,
            len(findings),
            "on" if enabled else "off",
            "" if enabled else " ([checks] assumption_gate), so none fails",
        )
    )
    return 1 if enabled and findings else 0


if __name__ == "__main__":
    sys.exit(main())
