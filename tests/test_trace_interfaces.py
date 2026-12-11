"""trace.py's IF-### interface-seam tier — WI-521 slice 3 split this from
tests/test_trace.py by behavior boundary (M-06).

The interface catalog trace.py reads at process.md §8: IF id integrity and the
owner-shape --strict findings, the warn-first IF+CMP schema tier (WI-443 / OI-14
part B), the endpoint reachability advisory, the OI-67 owner/consumers reshape
and IF carriage, and the one ruled home for a seam citation — the TC's `Verifies`
cell joined against interfaces.toml (WI-065). Every test here rides a
scaffold-driven trace.py subprocess run, the same heavy class as the module it
came out of, so it is unmarked, in the full tier beside test_trace.

What stays in tests/test_trace.py is the SN->SR->LLR->TC spine: the orphan /
strict gates, the verification-category buckets, the schema-safe extra columns,
the SN status vocabulary, the Drafted exemptions and the accepted-phase
completeness rule.

Implements: TC-244
"""

import re

import pytest

from conftest import KIT, SCRIPTS, record_ids, run_py
from conftest import make_minimal_project as _make_minimal_project
import tomllib
from conftest import load_script


# --- WI-056: the IF-### interface-seam tier (process.md §8) ---------------------
# trace.py now reads the interface catalog (the SR-002-era gap): IF id integrity,
# the owner-SHAPE findings (a --strict finding, like PB's), and a warn-only
# reachability advisory. The full architecture-connectivity coverage lives in
# check_trajectory.

IF_HEADER = (
    "IF-ID,Direction,ThisProject,Counterpart,Contract,Req-Refs,Version,"
    "Stability,Status,Component,Notes\n"
)


def _ifs_toml(body):
    """The CSV bodies below as the TOML carrier the tier moved to at WI-443.

    Translated rather than rewritten at every call site for the reason
    test_trajectory_arch states: these tests are about back-links, endpoints and
    seam citations, and burying their subject under a schema migration would
    cost more than it proves. `Status` is DROPPED — the column retired with the
    ruling. The CSV carrier itself keeps a test of its own
    (`test_legacy_interfaces_csv_still_reads_through_the_carrier`)."""
    import csv as _csv
    import io as _io

    # The fixture bodies keep the legacy CSV's column shape because that is what
    # the legacy carrier holds; the translation applies the renames the registry
    # took. OI-67 (ruled (a), 2026-08-29) is the latest: the row is ONE OWNER,
    # ITS CONSUMERS AND A TYPED STATEMENT, so `ThisProject` is now the `owner`
    # (the providing THING, in the one spelling `consumers` uses) and `Contract`
    # is the `data` summary. `Direction` and `Req-Refs` translate to NOTHING —
    # flow is the shape of the row, and the spine link is reached THROUGH the
    # owner rather than stated on it.
    keys = [
        ("ThisProject", "owner"),
        ("Contract", "data"),
        ("Version", "version"),
        ("Stability", "status"),
        ("Component", "component"),
        ("Notes", "notes"),
    ]
    out = []
    for r in _csv.DictReader(_io.StringIO(IF_HEADER + body)):
        rid = (r.get("IF-ID") or "").strip()
        if not rid:
            continue
        out.append("[interface.{}]".format(rid))
        # `channel` is REQUIRED and closed. The bodies below are module-to-module
        # seams, so `call` is the honest seed; a test about the vocabulary itself
        # writes TOML directly.
        out.append('channel = "call"')
        consumers = [
            _endpoint(c) for c in (r.get("Counterpart") or "").split(";") if c.strip()
        ]
        out.append(
            "consumers = [{}]".format(
                ", ".join('"{}"'.format(c.replace('"', '\\"')) for c in consumers)
            )
        )
        r["ThisProject"] = _owner_cell(r.get("ThisProject"))
        for col, key in keys:
            value = (r.get(col) or "").strip()
            if value:
                out.append('{} = """{}"""'.format(key, value))
        out.append("")
    return "\n".join(out) + "\n"


# The parties the fixtures' rows name, declared the way the registry header
# declares them (revision 35): one `# External party:` line each.
PARTY_HEADER = (
    "# External party: git\n"
    "# External party: downstream adopter\n"
    "# External party: agent CLI\n\n"
)

LIVE_COMPONENT = """
[component.CMP-001]
name = "Demo"
category = "software"
status = "Drafted"
"""


def make_minimal_project(root):
    """The conftest project with one live component row, CMP-001: every
    interface endpoint here names it or a declared party (revision 35).

    Its interface checks dial is off. These scenarios are the interface row
    rules, and since WI-1024 a fixture interface no test case reaches fails
    the strict run; that coverage rule is `tests/test_constrains.py`'s
    subject. The dial silences it, and the stale and call-form findings with
    it, so the seam-citation and call-form cases below turn it back on, since
    they read those rules."""
    _make_minimal_project(root)
    _live_component(root)
    _interface_checks(root, on=False)
    record_ids(root)


def _interface_checks(root, on):
    """Set the scaffold's `[checks] interfaces_check` dial."""
    process = root / "docs" / "process.toml"
    text = process.read_text(encoding="utf-8")
    old, new = ("false", "true") if on else ("true", "false")
    assert "interfaces_check = " + old in text or "interfaces_check = " + new in text
    process.write_text(
        text.replace("interfaces_check = " + old, "interfaces_check = " + new),
        encoding="utf-8",
    )


def _live_component(scaffold):
    """The scaffold's component registry with one live row, CMP-001: an
    endpoint names a live component (revision 35), so a row has one to name."""
    cmps = scaffold / "docs" / "requirements" / "components.toml"
    text = cmps.read_text(encoding="utf-8") if cmps.exists() else ""
    if "[component.CMP-001]" not in text:
        cmps.write_text(text + LIVE_COMPONENT, encoding="utf-8")


def _endpoint(value):
    """A fixture body's endpoint in the form an interface row takes since
    revision 35. The bodies keep the spelling they were written in: a path
    names the module's component, CMP-001 in this scaffold, and a bare actor
    name is that `external:` party. An `external:` party, a component id and
    an id the test is ABOUT pass through as written."""
    v = value.strip()
    if v.startswith("external:") or re.match(r"^[A-Z]+-\d+$", v):
        return v
    if "/" in v:
        return "CMP-001"
    return "external:" + v


def _owner_cell(cell):
    """A fixture body's owner cell with each `;`-separated endpoint in its
    revision 35 form (`_endpoint`), empty staying empty."""
    return ";".join(_endpoint(v) for v in (cell or "").split(";") if v.strip())


def _write_ifs(scaffold, body):
    _live_component(scaffold)
    (scaffold / "docs" / "requirements" / "interfaces.toml").write_text(
        PARTY_HEADER + _ifs_toml(body), encoding="utf-8"
    )
    record_ids(scaffold)


def _report(scaffold):
    return (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")


def test_if_tier_integrity(scaffold):
    """Implements: TC-044"""
    make_minimal_project(scaffold)
    # A clean seam: the owner is a module path LLR-001's `Module` names.
    _write_ifs(
        scaffold,
        "IF-001,Provides,src/demo,downstream adopter,"
        '"request: a command line; answer: cli --help exits 0",'
        "SR-001,v1,Stable,Active,,\n",
    )
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "interfaces=1 interface-findings=0" in proc.stdout

    # An ID-SHAPED owner -> a --strict finding. This was the `Req-Refs` back-link
    # rule until OI-67 (ruled (a), 2026-08-29): the spine link is REACHED through
    # the owner now, so stating a requirement id in the cell that must hold the
    # providing THING is the wrong shape rather than a missing link.
    _write_ifs(scaffold, 'IF-001,Provides,SR-001,git,"pushes",,v1,Stable,Active,,\n')
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1
    assert "IF IF-001 Owner='SR-001' names a requirement or design id" in _report(
        scaffold
    )

    # And it is the SHAPE that is wrong, not the resolution: an id nothing
    # resolves reports the same finding, in the same words.
    _write_ifs(scaffold, 'IF-001,Provides,LLR-999,git,"pushes",,v1,Stable,Active,,\n')
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1
    assert "IF IF-001 Owner='LLR-999' names a requirement or design id" in _report(
        scaffold
    )

    # A malformed IF id joins the always-on integrity floor (--strict-integrity).
    _write_ifs(
        scaffold, 'IF-1x,Provides,src/demo,git,"pushes",SR-001,v1,Stable,Active,,\n'
    )
    proc = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert proc.returncode == 1
    assert "malformed" in _report(scaffold)


def test_a_row_with_no_in_tree_endpoint_is_a_strict_finding(scaffold):
    # Adversarial review 2026-08-29, F2. An `external:` owner is exempt from
    # the reachability advisory (an external party has no design row) — and
    # that exemption used to be the row's LAST rule, so a row whose far side
    # was `external:` too owed nothing to anybody: not a design row, not a
    # `Contract IF-###:` body (the armed gate states our reading of an external
    # surface in the header of the kit module that FACES it, and here there is
    # none). A crossing between two external parties is `external.toml`'s row,
    # not this tier's.
    make_minimal_project(scaffold)
    _live_component(scaffold)
    req = scaffold / "docs" / "requirements"
    all_external = PARTY_HEADER + (
        "[interface.IF-001]\n"
        'owner = "external:git"\n'
        'consumers = ["external:downstream adopter"]\n'
        'channel = "git"\n'
        'data = "the ref state"\n'
        'status = "Drafted"\n'
    )
    (req / "interfaces.toml").write_text(all_external, encoding="utf-8")
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "IF IF-001 has no in-tree endpoint" in _report(scaffold)

    # The other half: ONE kit module on the far side and the row is a seam of
    # this system again — the rule is "no endpoint in the tree", not "the owner
    # is external".
    (req / "interfaces.toml").write_text(
        all_external.replace(
            'consumers = ["external:downstream adopter"]', 'consumers = ["CMP-001"]'
        ),
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "no in-tree endpoint" not in _report(scaffold)


# --- WI-443 / OI-14 part B: the IF+CMP schema tier, WARN-FIRST -----------------
# The ruled sequencing is advisory-until-the-corpus-converges, so EVERY test in
# this section asserts the WARN TEXT and `returncode == 0` under `--strict`. A
# rule that fails a gate here would be this slice overreaching its ruling; a
# rule that says nothing would be the state OI-14 spent three days measuring the
# drift of. Both halves are pinned, per rule.

CLEAN_IF = (
    'IF-001,Provides,src/demo,external:git,"request: a ref; answer: reads the ref state",'
    "SR-001,v1,Accepted,Active,,\n"
)


def _warn_run(scaffold, body):
    """`--strict` over one IF row; returns stdout and asserts the exit is
    UNTOUCHED — the warn-first contract, checked at every call site rather than
    once, because 'advisory' is the property most easily lost by accident."""
    _write_ifs(scaffold, body)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    return proc.stdout


def test_clean_if_row_trips_none_of_the_new_rules(scaffold):
    # The other half of every test below: a clean row must be SILENT, or a rule
    # that fires on everything would pass each fires-on-a-defect assertion.
    make_minimal_project(scaffold)
    out = _warn_run(scaffold, CLEAN_IF)
    for noise in (
        "Data names WI-",
        "cites decision",
        "Data argues",
        "characters (ceiling",
        "has empty required field",
        "closed vocabulary",
        "is not a component id",
        "carries the retired",
    ):
        assert noise not in out, noise


def test_a_retired_cell_is_a_strict_finding(scaffold):
    # OI-67 slice 6, the armed gate's registry half: the five cells the ruling
    # took off the row are the wrong SHAPE wherever they still appear — a
    # `contract` (the definition has one home, the owner's header), a
    # `provider`/`req_refs`/`signal`/`signal_note` (derived, or retired with
    # nothing in their place). Each is named by key; the legacy summarizing
    # warning is gone. ONE finding per retired KEY, naming the rows that carry
    # it (adversarial review 2026-08-29, F7) — the registry is what carries a
    # retired column, and a per-row copy of one column's finding says the same
    # thing N times.
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "interfaces.toml").write_text(
        PARTY_HEADER + "[interface.IF-001]\n"
        'owner = "CMP-001"\n'
        'consumers = ["external:git"]\n'
        'channel = "call"\n'
        'contract = "the definition, in the wrong home"\n'
        'req_refs = ["SR-001"]\n'
        'version = "v1"\n'
        'status = "Drafted"\n',
        encoding="utf-8",
    )
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    report = _report(scaffold)
    assert "carries the retired `contract` cell (set on IF-001)" in report
    assert "carries the retired `req_refs` cell (set on IF-001)" in report
    assert "legacy `contract` cell" not in proc.stdout
    # Delete them and the row is clean: the finding is the cell, not the row.
    (scaffold / "docs" / "requirements" / "interfaces.toml").write_text(
        PARTY_HEADER + "[interface.IF-001]\n"
        'owner = "CMP-001"\n'
        'consumers = ["external:git"]\n'
        'channel = "call"\n'
        'data = "request: a ref; answer: its state"\n'
        'version = "v1"\n'
        'status = "Drafted"\n',
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "carries the retired" not in _report(scaffold)


def test_a_retired_column_in_a_legacy_csv_header_is_a_strict_finding(scaffold):
    # THE HOLE THE PRESENCE RULE CLOSES (adversarial review 2026-08-29, F7).
    # The retired SHAPE is the key, not its value: under the legacy CSV carrier
    # a header column is present on EVERY row whether or not anyone filled it
    # in, so a value test read a retired column with empty cells as absent and
    # a registry could carry it indefinitely by keeping it blank. Reported ONCE
    # per column, naming the header — not once per row, which would say the
    # same thing as many times as the registry has rows.
    make_minimal_project(scaffold)
    req = scaffold / "docs" / "requirements"
    (req / "interfaces.toml").unlink()  # the CSV is the ONLY home, not a second
    (req / "interfaces.csv").write_text(
        "# External party: git\n"
        "IF-ID,Owner,Consumers,Channel,Data,Contract,Version,Status\n"
        "IF-001,CMP-001,external:git,call,the ref state,,v1,Drafted\n"
        "IF-002,CMP-001,external:git,call,the commit range,,v1,Drafted\n",
        encoding="utf-8",
    )
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    report = _report(scaffold)
    assert (
        "carries the retired `contract` cell (the header column `Contract`)" in report
    )
    assert report.count("carries the retired") == 1, report
    # Drop the column and the registry is clean — the finding is the column.
    (req / "interfaces.csv").write_text(
        "# External party: git\n"
        "IF-ID,Owner,Consumers,Channel,Data,Version,Status\n"
        'IF-001,CMP-001,external:git,call,"request: a ref; answer: its state",v1,'
        "Drafted\n"
        'IF-002,CMP-001,external:git,call,"request: a range; answer: commits",v1,'
        "Drafted\n",
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "carries the retired" not in _report(scaffold)


def test_an_empty_retired_cell_and_a_nested_sub_table_are_refused_by_the_carrier(
    scaffold,
):
    # The other two shapes the 2026-08-29 review named, PINNED HERE rather than
    # re-implemented in `interface_findings`: `spine_carrier.load` already
    # refuses both over every TOML registry it reads, this tier included, and a
    # second copy of a rule that already fires is exactly what the 0→A→B rule
    # forbids. `provider = ""` is the explicit-empty refusal (under this
    # carrier an unset cell is an ABSENT key); `[interface.IF-002.legacy]` is
    # the nested-table refusal (a cell that is itself a table is not a cell).
    # Both land as a REFUSAL rather than a report — the fail-closed half of the
    # carrier fork — so `--strict` fails either way.
    make_minimal_project(scaffold)
    ifs = scaffold / "docs" / "requirements" / "interfaces.toml"
    clean = PARTY_HEADER + (
        "[interface.IF-001]\n"
        'owner = "CMP-001"\n'
        'consumers = ["external:git"]\n'
        'channel = "call"\n'
        'data = "request: a ref; answer: its state"\n'
        'status = "Drafted"\n'
    )
    ifs.write_text(clean, encoding="utf-8")
    record_ids(scaffold)
    assert run_py(["scripts/trace.py", "--strict"], cwd=scaffold).returncode == 0

    ifs.write_text(clean + 'provider = ""\n', encoding="utf-8")
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode != 0, proc.stdout + proc.stderr
    assert "IF-001 sets `provider` to an EMPTY STRING" in proc.stdout + proc.stderr

    ifs.write_text(
        clean + '\n[interface.IF-001.legacy]\ncontract = "an old body"\n',
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode != 0, proc.stdout + proc.stderr
    assert "IF-001.legacy is a TABLE, not a cell" in proc.stdout + proc.stderr


def test_channel_refuses_an_unknown_value_as_a_warn(scaffold):
    # `Channel` is a CLOSED vocabulary of what crosses (OI-67). It types the
    # medium, not a signal: no cell says whether a signal is discrete or
    # variable, and nothing stands in for that distinction. Written straight to
    # TOML: `_write_ifs` supplies `channel = "call"`, and the point here is a
    # value the vocabulary does not contain.
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "interfaces.toml").write_text(
        PARTY_HEADER + "[interface.IF-001]\n"
        'owner = "CMP-001"\n'
        'consumers = ["external:git"]\n'
        'channel = "analog"\n'
        'data = "reads the ref state"\n'
        'version = "v1"\n'
        'status = "Accepted"\n',
        encoding="utf-8",
    )
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr  # warn-first
    assert "IF IF-001 has Channel='analog'" in proc.stdout
    assert "not in the closed vocabulary" in proc.stdout
    assert "bytes, call, cli, env, exit-code, file, git, stdout" in proc.stdout


def test_acceptance_refuses_an_unknown_value_as_a_warn(scaffold):
    # The successor of the `Stability=Provisional` case (WI-442). `Provisional`
    # was the real value four live rows carried while `Stability` was declared by
    # process.md §8 and validated by nothing; the vocabulary is closed now, and
    # the check has to bite on the SUCCESSOR column or the lesson was migrated
    # away rather than kept.
    make_minimal_project(scaffold)
    out = _warn_run(scaffold, CLEAN_IF.replace(",v1,Accepted,", ",v1,Provisional,"))
    assert "IF IF-001 has Status='Provisional'" in out
    assert "Accepted, Drafted" in out


def test_cmp_state_refuses_an_unknown_value_as_a_warn(scaffold):
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "components.toml").write_text(
        '[component.CMP-001]\nname = "Core"\ncategory = "software"\n'
        'status = "in-flight"\n',
        encoding="utf-8",
    )
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "CMP CMP-001 has Status='in-flight'" in proc.stdout
    assert "not in the closed vocabulary" in proc.stdout


# --- the SN tier's Status vocabulary (the enum floor's fourth tier) -----------
# `ENUM_FIELDS["SN"]["Status"]` was DECLARED while analyze()'s enum fold ran over
# `{"SR", "LLR", "TC"}` only, so a need could carry any word at all and no checks
# said so. These two are the always-on floor's fires-on-a-defect / silent-on-a-
# clean-row pair, run through the CLI like every other vocabulary case above.
NEEDS_TOML = """[need.SN-001]
status = "{status}"
priority = "M"
need = "Add two numbers."
why = "Demo."
acceptance = "add(1,2) gives 3."
"""


def _needs_on_toml(scaffold, status):
    """Re-home the scaffold's need tier on the TOML carrier at one status.

    The markdown file is REMOVED, not left beside it: `spine_carrier.resolve`
    refuses both homes at once (and that refusal is the rule working), which is
    the same reason `use_legacy_spine_carrier` drops the home it is not using."""
    req = scaffold / "docs" / "requirements"
    (req / "stakeholder-needs.md").unlink(missing_ok=True)
    (req / "stakeholder-needs.toml").write_text(
        NEEDS_TOML.format(status=status), encoding="utf-8"
    )


def test_sn_status_outside_the_closed_vocabulary_is_an_integrity_finding(scaffold):
    make_minimal_project(scaffold)
    _needs_on_toml(scaffold, "Bananas")
    proc = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert "SN SN-001 has Status='Bananas'" in proc.stdout
    assert "not in the closed vocabulary" in proc.stdout
    # INTEGRITY-class, so it gates at the always-on floor rather than waiting for
    # --strict-schema at DevStg-Impl (the D-9 correction C1 routing).
    assert proc.returncode == 1, proc.stdout + proc.stderr


def test_every_declared_sn_status_leaves_the_enum_floor_silent(scaffold):
    # The other half: a rule that fired on everything would pass the assertions
    # above. All three live vocabulary words, each on its own scaffold run. The
    # word under test sits on a second need nothing cites: SN-001 stays
    # Accepted, since its SR is, and an accepted child under an unaccepted
    # parent is an integrity finding of its own (parent first).
    make_minimal_project(scaffold)
    for status in ("Drafted", "Accepted", "Founded"):
        _needs_on_toml(scaffold, "Accepted")
        needs = scaffold / "docs" / "requirements" / "stakeholder-needs.toml"
        second = NEEDS_TOML.replace("SN-001", "SN-002").format(status=status)
        text = needs.read_text(encoding="utf-8") + "\n" + second
        needs.write_text(text, encoding="utf-8")
        record_ids(scaffold)
        proc = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
        assert "closed vocabulary" not in proc.stdout, status
        assert proc.returncode == 0, status + proc.stdout + proc.stderr


def test_missing_required_if_field_is_a_warn(scaffold):
    """Implements: TC-189"""
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "interfaces.toml").write_text(
        PARTY_HEADER + "[interface.IF-001]\n"
        'owner = "CMP-001"\n'
        'consumers = ["external:git"]\n'
        'data = "reads the ref state"\n'
        'version = "v1"\n'
        'status = "Accepted"\n',  # no `channel`
        encoding="utf-8",
    )
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "IF IF-001 has empty required field Channel" in proc.stdout


def test_work_item_id_in_data_is_a_refuse_class_warn(scaffold):
    # ~24% of live rows carried one when the rule was written. A work-item id
    # AGES, and a cancelled row's id sitting in the cell still reads as
    # authority. The four form rules moved from `Contract` to `Data` unchanged
    # at OI-67 — the cell they police is the row's typed statement now.
    make_minimal_project(scaffold)
    out = _warn_run(
        scaffold,
        CLEAN_IF.replace("reads the ref state", "reads the ref state (WI-374)"),
    )
    assert "IF IF-001 Data names WI-374" in out
    assert "belongs in the log" in out


def test_decision_citation_in_data_is_a_refuse_class_warn(scaffold):
    make_minimal_project(scaffold)
    out = _warn_run(
        scaffold,
        CLEAN_IF.replace("reads the ref state", "reads the ref state per D-9"),
    )
    assert "IF IF-001 Data cites decision D-9" in out


def test_a_crossing_id_is_not_read_as_a_decision(scaffold):
    # The narrowing that a broader `<LETTER>-<n>` pattern got wrong: it read the
    # part-A data pack's own crossing ids (M-10) as rulings, which is a check
    # inventing a rule nobody wrote.
    make_minimal_project(scaffold)
    out = _warn_run(
        scaffold, CLEAN_IF.replace("reads the ref state", "the M-10 crossing")
    )
    assert "cites decision" not in out


def test_rationale_connective_in_data_warns(scaffold):
    make_minimal_project(scaffold)
    for word in ("because", "rather than", "so that", "since"):
        out = _warn_run(
            scaffold,
            CLEAN_IF.replace("reads the ref state", "reads it " + word + " it must"),
        )
        assert "Data argues ('{}')".format(word) in out, word
        assert "move the ARGUMENT to the Rationale column" in out
        # The CITATION half now points at the log, not at Rationale: the owner
        # ruling forbids a citation frame in any living registry cell, so the
        # advice that used to send it next door would send it somewhere it is
        # equally forbidden.
        assert "any citation inside it to the log" in out


def test_a_long_form_cell_draws_no_length_line(scaffold):
    """Implements: TC-694"""
    # The 160-character ceiling retired with the generated form cell (WI-1025):
    # once code states a body the cell is the whole form, as long as it needs.
    make_minimal_project(scaffold)
    out = _warn_run(scaffold, CLEAN_IF.replace("reads the ref state", "x" * 400))
    assert "characters (ceiling" not in out


def _cases_name(scaffold, ids):
    """TC-001's verifies cell names the interfaces `ids` beside its
    requirements, so with the interface checks on each fixture row reaches a
    test case and interface coverage adds no finding of its own."""
    cases = scaffold / "docs" / "test" / "test-cases.csv"
    text = cases.read_text(encoding="utf-8")
    old = "TC-001,SR-001;LLR-001,"
    assert old in text
    new = "TC-001,SR-001;LLR-001;{},".format(";".join(ids))
    cases.write_text(text.replace(old, new), encoding="utf-8")


def _finding_run(scaffold, body):
    """`--strict` over the IF rows `body` that is expected to FAIL: (stdout,
    its FINDING lines)."""
    _write_ifs(scaffold, body)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    return proc.stdout, [x for x in proc.stdout.splitlines() if x.startswith("FINDING")]


OFF_GRAMMAR_IF = CLEAN_IF.replace(
    "request: a ref; answer: reads the ref state", "reads the ref state"
)


def test_a_crossing_call_form_off_the_grammar_fails_the_strict_check(scaffold):
    """Implements: TC-694"""
    # The clean row is a call row whose far side is an external party: in the
    # grammar it passes; as no typed request and answer it is one finding,
    # and the strict check fails. The interface checks are on: under their
    # opt-out the call form is not judged.
    make_minimal_project(scaffold)
    _interface_checks(scaffold, on=True)
    _cases_name(scaffold, ["IF-001"])
    out = _warn_run(scaffold, CLEAN_IF)
    assert "call form" not in out
    _out, found = _finding_run(scaffold, OFF_GRAMMAR_IF)
    assert found == [
        "FINDING (interface): IF IF-001 call form is not a typed request and "
        "answer: a crossing call row's form reads `request: <what is passed>; "
        "answer: <what returns>`, in that order"
    ], found


def test_the_console_cuts_the_call_form_class_at_ten_and_the_report_lists_all(
    scaffold,
):
    """Implements: TC-694"""
    make_minimal_project(scaffold)
    _interface_checks(scaffold, on=True)
    _cases_name(scaffold, ["IF-{:03d}".format(i) for i in range(1, 13)])
    rows = "".join(
        OFF_GRAMMAR_IF.replace("IF-001,", "IF-{:03d},".format(i), 1)
        for i in range(1, 13)
    )
    out, found = _finding_run(scaffold, rows)
    assert len([x for x in found if "call form is not" in x]) == 10, found
    assert "... +2 more interface finding(s) in the report" in out
    assert _report(scaffold).count("call form is not a typed request") == 12


def test_semicolon_joined_endpoint_is_several_endpoints(scaffold):
    # A far side is a LIST, and each entry is judged on its own: one entry
    # outside the two forms is one finding naming it, never the whole cell.
    make_minimal_project(scaffold)
    out = _toml_finding_run(
        scaffold, _if_row(consumers='["CMP-001", "external:git", "docs/log.md"]')
    )
    assert "IF IF-001 Consumers='docs/log.md' is not a component id" in out
    assert "Consumers='CMP-001'" not in out
    assert "Consumers='external:git'" not in out


# --- 2026-08-15 interface rework, step 2: endpoint validation ------------------
# The rule the plan asks for: an endpoint that resolves to NOTHING and carries no
# external marker is a named warn — in EITHER endpoint column, path-shaped or
# not. Before this, the classifier guessed from spelling, so a name-shaped rot
# was silently "an external actor" and a real actor could never be distinguished
# from one.


def test_an_endpoint_outside_both_forms_is_a_strict_finding(scaffold):
    # An actor's name without the `external:` prefix is neither a component nor
    # a party: one finding naming the cell, at the strict tier.
    make_minimal_project(scaffold)
    out = _toml_finding_run(scaffold, _if_row(consumers='["agent CLI"]'))
    assert "IF IF-001 Consumers='agent CLI' is not a component id" in out


def test_a_declared_party_passes_and_an_undeclared_one_is_named(scaffold):
    make_minimal_project(scaffold)
    out = _toml_warn_run(scaffold, _if_row(consumers='["external:agent CLI"]'))
    assert "Consumers=" not in out
    out = _toml_finding_run(scaffold, _if_row(consumers='["external:somebody"]'))
    assert (
        "IF IF-001 Consumers='external:somebody' names a party the registry "
        "header does not declare" in out
    )


def test_a_bare_external_marker_names_nobody_and_is_a_finding(scaffold):
    # A cell that claims externality without saying what is on the far side.
    make_minimal_project(scaffold)
    out = _toml_finding_run(scaffold, _if_row(consumers='["external:"]'))
    assert "IF IF-001 Consumers='external:' names no party" in out


def test_the_owner_endpoint_is_validated_too_not_just_consumers(scaffold):
    make_minimal_project(scaffold)
    out = _toml_finding_run(scaffold, _if_row(owner='"src/gone"'))
    assert "IF IF-001 Owner='src/gone' is not a component id" in out
    out = _toml_finding_run(scaffold, _if_row(owner='"CMP-099"'))
    assert "IF IF-001 Owner='CMP-099' names no live component row" in out


# --- OI-67 ruled (a): the Owner cell is the providing THING, plus carriage -----
# The owner is one endpoint in the one spelling `consumers` uses — a module path,
# a file or directory path, or an `external:` party — and the SHAPE is a --strict
# finding, because an id-typed owner and a path-typed provider were the same fact
# in two spellings and only one of them survived. Q3's carriage rules (an IF may
# name another IF as the bundle carrying it, and that graph must be acyclic and
# bounded) stay warn-first beside it: the bound is provisional.


def _if_row(**kw):
    base = {
        "owner": "CMP-001",
        "consumers": '["external:git"]',
        "channel": "call",
        "data": "request: a ref; answer: reads the ref state",
        "version": '"v1"',
        "status": '"Drafted"',
    }
    base.update(kw)
    lines = ["[interface.IF-001]"]
    for k, v in base.items():
        lines.append("{} = {}".format(k, v if v.startswith(("[", '"')) else '"%s"' % v))
    return "\n".join(lines) + "\n"


def _toml_write(scaffold, text):
    _live_component(scaffold)
    (scaffold / "docs" / "requirements" / "interfaces.toml").write_text(
        PARTY_HEADER + text, encoding="utf-8"
    )
    record_ids(scaffold)


def _toml_warn_run(scaffold, text):
    _toml_write(scaffold, text)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr  # warn-first, always
    return proc.stdout


def _toml_finding_run(scaffold, text):
    """`--strict` over one IF row that is expected to FAIL, returning stdout.

    The owner-shape rules are the one arm of this tier that GATES, so their call
    sites assert the nonzero exit as loudly as the warn-first sites assert the
    zero one — a finding that stopped joining the failure set would otherwise
    read as a passing test."""
    _toml_write(scaffold, text)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    return proc.stdout


def test_an_owner_that_names_a_requirement_or_design_row_is_a_finding(scaffold):
    # The shape OI-67 retired, and BOTH tiers are wrong for the same reason: a
    # design row's module IS the providing thing, so naming the row instead of
    # the thing states a derivable fact in a second spelling.
    make_minimal_project(scaffold)
    for oid in ('"SR-001"', '"LLR-001"'):
        out = _toml_finding_run(scaffold, _if_row(owner=oid))
        assert "names a requirement or design id" in out, oid
        assert "an endpoint is a component" in out, oid


def test_an_owner_that_is_a_component_or_a_declared_party_is_the_clean_shape(
    scaffold,
):
    # The other half, and the one that keeps the rule from firing on
    # everything: a live component id and a declared `external:` party are the
    # two legitimate spellings, and neither reports. A path, the spelling
    # before revision 35, is a finding.
    make_minimal_project(scaffold)
    for owner, extra in (
        ("CMP-001", {}),
        # An `external:` owner needs a component on its FAR SIDE to be a seam
        # of this system at all — the default `consumers` cell is itself
        # `external:git`, which is
        # `test_a_row_with_no_in_tree_endpoint_is_a_strict_finding`'s subject
        # and not this test's. The owner spelling is what is under test here.
        ("external:git", {"consumers": '["CMP-001"]'}),
    ):
        out = _toml_warn_run(scaffold, _if_row(owner='"%s"' % owner, **extra))
        assert "Owner=" not in out, owner
        assert "no in-tree endpoint" not in out, owner
    for path in ("src/demo", "docs/status.md"):
        out = _toml_finding_run(scaffold, _if_row(owner='"%s"' % path))
        assert "Owner='%s' is not a component id" % path in out, path


def test_an_owner_naming_several_endpoints_is_a_finding(scaffold):
    # One row has ONE owner: a `;`-joined cell is a bundle wearing one row's
    # clothes, and the ruling splits it or declares a carrier on `carried_by`.
    make_minimal_project(scaffold)
    out = _toml_finding_run(scaffold, _if_row(owner='"CMP-001;CMP-002"'))
    assert "names 2 endpoints" in out
    assert "one row has ONE owner" in out


def test_the_far_side_names_the_direction_and_both_or_neither_is_a_warn(scaffold):
    """Implements: TC-182"""
    # THE FAR SIDE IS EXACTLY ONE OF `requestors` / `consumers` (OI-67, the
    # owner's own addition): the key name is the direction. Both or neither is
    # reported WARN-FIRST — the same tier as an empty required cell, because a
    # row with no far side is incomplete (an adopter mid-migration), where an
    # id-shaped owner is wrong (the retired meaning, stated) and gates.
    make_minimal_project(scaffold)
    consumers_line = 'consumers = ["external:git"]\n'
    neither = _if_row().replace(consumers_line, "")
    out = _toml_warn_run(scaffold, neither)
    assert "IF IF-001 names neither Requestors and Consumers" in out
    both = _if_row(requestors='["CMP-001"]')
    out = _toml_warn_run(scaffold, both)
    assert "IF IF-001 names both Requestors and Consumers" in out
    # ...and a requestors-only row is the clean shape, exactly as consumers-only is.
    only = _if_row(requestors='["CMP-001"]').replace(consumers_line, "")
    assert "Requestors and Consumers" not in _toml_warn_run(scaffold, only)


def test_a_missing_owner_is_the_required_field_rule_not_a_second_one(scaffold):
    """Implements: TC-182"""
    # One defect, one sentence: an empty cell is already "has empty required
    # field Owner", and saying it twice teaches the reader there are two rules.
    make_minimal_project(scaffold)
    text = _if_row()
    out = _toml_warn_run(scaffold, text.replace('owner = "CMP-001"\n', ""))
    assert "IF IF-001 has empty required field Owner" in out
    assert "Owner=" not in out


def test_carried_by_resolves_and_a_self_carrier_is_named_as_such(scaffold):
    make_minimal_project(scaffold)
    out = _toml_warn_run(scaffold, _if_row(carried_by='"IF-404"'))
    assert "IF IF-001 CarriedBy references unknown IF-404" in out
    out = _toml_warn_run(scaffold, _if_row(carried_by='"IF-001"'))
    assert "CarriedBy names itself — leave the cell empty" in out


def test_a_carriage_cycle_is_reported_once_per_row_on_it(scaffold):
    # The obligation Q3 created: `IF-A carried by IF-B carried by IF-A` is
    # representable the moment a link may point at its own tier.
    make_minimal_project(scaffold)
    text = _if_row(carried_by='"IF-002"') + _if_row().replace(
        "IF-001", "IF-002"
    ).replace('status = "Drafted"\n', 'status = "Drafted"\ncarried_by = "IF-001"\n')
    out = _toml_warn_run(scaffold, text)
    assert out.count("sits on a CarriedBy CYCLE") == 2


def test_carriage_deeper_than_the_bound_warns_and_two_is_clean(scaffold):
    make_minimal_project(scaffold)

    def chain(n):
        # IF-001 -> IF-002 -> ... -> IF-00n, the last carrying nothing.
        out = []
        for i in range(1, n + 1):
            row = _if_row().replace("IF-001", "IF-00%d" % i)
            if i < n:
                row = row.replace(
                    'status = "Drafted"\n',
                    'status = "Drafted"\ncarried_by = "IF-00%d"\n' % (i + 1),
                )
            out.append(row)
        return "".join(out)

    assert "carriers deep" not in _toml_warn_run(scaffold, chain(3))  # depth 2
    out = _toml_warn_run(scaffold, chain(4))  # depth 3
    assert "IF IF-001 is 3 carriers deep (bound 2)" in out
    assert "the bound is provisional" in out


def test_the_retired_direction_column_closes_no_vocabulary_here(scaffold):
    # Step 1 closed `Direction`'s vocabulary — the one IF column process.md §8
    # stated and nothing checked. WI-455 then retired the column itself (OI-60
    # ruled (a)): flow is the SHAPE of the row, owner -> consumers. The
    # vocabulary must go WITH it, or the tier keeps refusing values for a cell
    # no row is allowed to carry — and the enum survives, correctly, on the
    # BOUNDARY tier, which is the collision the shed closed.
    make_minimal_project(scaffold)
    out = _warn_run(scaffold, CLEAN_IF.replace("IF-001,Provides,", "IF-001,Serves,"))
    assert "Direction" not in out
    assert "Consumes, Provides" not in out


def test_if_placeholder_and_absent_are_free(scaffold):
    # The scaffold ships an inert IF-000 placeholder: no interface section, passes.
    make_minimal_project(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "interfaces=" not in proc.stdout  # only the -000 placeholder
    # A truly absent registry is equally free.
    (scaffold / "docs" / "requirements" / "interfaces.toml").unlink()
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_legacy_interfaces_csv_still_reads_through_the_carrier(scaffold):
    # NEVER-BREAKING, WI-443: the tier's home is `interfaces.toml` now, but an
    # adopter who has not migrated still has `interfaces.csv` — and it must keep
    # loading, including a pre-WI-056 file with no Notes column (the missing cell
    # reads as empty) and the retired `Status` column (an unknown column is
    # simply carried, not a crash).
    make_minimal_project(scaffold)
    req = scaffold / "docs" / "requirements"
    (req / "interfaces.toml").unlink()  # the CSV is the ONLY home, not a second
    legacy = "IF-ID,Direction,ThisProject,Counterpart,Version,Stability,Status\n"
    # The RETIRED columns are gone from the header, and that is the rule rather
    # than tidiness: since the presence fix (2026-08-29) a retired column is a
    # strict finding wherever it is DECLARED, and a CSV header declares it on
    # every row (test_a_retired_column_in_a_legacy_csv_header_is_a_strict_finding).
    # What this test is about survives unchanged — the columns the tier retired
    # but never banned (`Direction`, `ThisProject`, `Counterpart`, `Stability`)
    # are simply carried, a pre-WI-056 file with no Notes column still reads,
    # and nothing crashes.
    _live_component(scaffold)
    (req / "interfaces.csv").write_text(
        PARTY_HEADER.rstrip("\n")
        + "\n"
        + legacy
        + "IF-001,Provides,CMP-001,external:git,v1,Stable,Active\n",
        encoding="utf-8",
    )
    record_ids(scaffold)
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "interfaces=1 interface-findings=0" in proc.stdout


def test_both_interface_carriers_at_once_is_refused(scaffold):
    # THE HOUSE RULE (spine_carrier.resolve): two homes for one fact is the state
    # a migration exists to LEAVE, so it is refused rather than resolved by
    # precedence — a precedence rule lets a half-finished migration keep working
    # while quietly reading the stale half, and nobody finds out.
    make_minimal_project(scaffold)
    req = scaffold / "docs" / "requirements"
    assert (req / "interfaces.toml").exists()
    (req / "interfaces.csv").write_text(
        "IF-ID,Direction,ThisProject,Counterpart,Contract,Req-Refs,Version,"
        "Stability,Component,Notes\n",
        encoding="utf-8",
    )
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode != 0
    assert "REFUSED" in (proc.stdout + proc.stderr)
    assert "BOTH carriers" in (proc.stdout + proc.stderr)


# --- WI-065: one ruled home for a seam citation — the TC's `Verifies` cell ------
# check_trajectory's seam-TC warn read IF-### ids out of `Verifies`, but trace's
# orphan rule used to reject any token that was not an SR/LLR id — so citing a
# seam the documented way passed one check and ORPHANED under the other, and the
# rule could not be satisfied honestly. Ruled: `Verifies` is the one citation
# cell, and trace joins IF tokens against the interface registry. Since WI-1024
# the one reader of that citation is trace itself: the interface coverage rule
# counts a naming case as reach, and check_trajectory's direct count retired.

TWO_MODULE_IFS = (
    'IF-001,Provides,src/demo,src/helper,"add() is called by the helper",'
    "SR-001,v1,Stable,Active,,sink\n"
    'IF-002,Consumes,src/helper,src/demo,"helper reads add()",'
    "SR-001,v1,Stable,Active,,source\n"
)

HELPER_SRC = '''"""A second module, so the connectivity checks are not vacuous."""

from demo import add


def twice(n):
    """Double a number via the seam. Implements: SR-001, LLR-001"""
    return add(n, n)
'''


def _seam_scaffold(scaffold, verifies):
    """A two-module project whose single TC cites `verifies` (no arch-map
    refresh since WI-455 — trace joins IF endpoints to LLR Module cells, and
    the derived inventory reads the source tree directly). The interface
    checks dial is on: the citation is how a seam reaches a test case."""
    make_minimal_project(scaffold)
    _interface_checks(scaffold, on=True)
    (scaffold / "src" / "helper.py").write_text(HELPER_SRC, encoding="utf-8")
    _write_ifs(scaffold, TWO_MODULE_IFS)
    (scaffold / "docs" / "test" / "test-cases.csv").write_text(
        "TC-ID,Verifies,Level,Method,Tier,Parameters,Expected,Automated,Evidence,Status\n"
        'TC-001,{},Unit,call add and assert the sum,Smoke,"a=1; b=2",'
        '"Satisfies SR-001 AcceptanceCriteria",Yes,'
        "tests/test_demo.py::test_add_sr001,Accepted\n".format(verifies),
        encoding="utf-8",
    )
    return scaffold


def test_a_seam_citation_joins_and_reaches_its_interface(scaffold):
    _seam_scaffold(scaffold, "SR-001;LLR-001;IF-001")

    # Half one: trace does not orphan the seam token.
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert "orphans=0" in proc.stdout, proc.stdout + proc.stderr
    assert "references unknown IF-001" not in _report(scaffold)

    # Half two: the SAME cell reaches the seam under the interface coverage
    # rule — the cited seam through its naming case, while its uncited sibling
    # is the one finding that fails the strict check, so this is not vacuous.
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "1 through a naming test case" in proc.stdout
    assert "1 unreached" in proc.stdout
    found = [ln for ln in proc.stdout.splitlines() if ln.startswith("FINDING")]
    assert found == [
        "FINDING (interface): interface coverage: IF-002 reaches no test case "
        "through a row constraining it or a case naming it"
    ], proc.stdout
    # check_trajectory's direct seam-citation count is retired.
    proc = run_py(["scripts/check_trajectory.py"], cwd=scaffold)
    assert "cited by no TC" not in proc.stderr


def test_unknown_seam_id_in_verifies_is_still_an_orphan(scaffold):
    # Accepting the IF vocabulary is not accepting anything IF-shaped: an id that
    # resolves to no interfaces.csv row is as wrong as an unknown SR.
    _seam_scaffold(scaffold, "SR-001;LLR-001;IF-999")
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1
    assert "TC TC-001 references unknown IF-999" in _report(scaffold)


def test_tc_citing_only_seam_ids_is_an_orphan(scaffold):
    # A seam citation SUPPLEMENTS the spine citation. Without this rule the new
    # vocabulary would let `Verifies=IF-001` alone pass, and a test would no
    # longer have to say which requirement it discharges.
    _seam_scaffold(scaffold, "IF-001")
    proc = run_py(["scripts/trace.py", "--strict"], cwd=scaffold)
    assert proc.returncode == 1
    assert "TC TC-001 cites only seam id(s)" in _report(scaffold)


# --- SR-211: each boundary interface is bridged or coincident (TC-244) ---------
# A seam that REALIZES a boundary crossing (a from- or to-external tie-back)
# either names the assumptions carrying its reading to an outcome (`bridged_by`)
# or records why its reading IS the outcome (`coincident`). Neither is a worklist
# line, never a gate; a bridging assumption nobody declared is a dangling
# reference, and gates. Internal seams are out of scope. Driven through the
# checker on ONE scaffold per worker (module-scoped: every case rewrites the
# whole interface registry before it runs), because each case is one registry
# state and the bootstrap is the cost. The whole rule waits for the tier: until
# the assumptions registry holds a real row, no boundary seam is judged.

BRIDGE_FRAME = """
[entity.EXT-001]
name = "Downstream adopter"
class = "operational"
description = "The team that adopts the package."
status = "Drafted"

[boundary.B-01]
entity = "EXT-001"
direction = "in"
carries = "the adopter's request"
system = "operation"
status = "Drafted"
"""

BRIDGE_ASSUMPTION = """
[assumption.DA-001]
effect_at = ["B-01"]
assumption = "An adopter reads the shipped guide before running the scaffold."
holds_when = "The adopter installs from the published package."
obstacle = "The adopter copies the scripts without the guide."
status = "Drafted"
standing = "active"
"""


def _bridge_if(iid, **cells):
    """One clean seam (the shape `_if_row` pins as clean) plus `cells`, each
    written as TOML verbatim: a list or a quoted string."""
    lines = [
        "[interface.{}]".format(iid),
        'owner = "CMP-001"',
        'consumers = ["external:git"]',
        'channel = "call"',
        'data = "request: a ref; answer: reads the ref state"',
        'version = "v1"',
        'status = "Drafted"',
    ]
    lines += ["{} = {}".format(k, v) for k, v in cells.items()]
    return "\n".join(lines) + "\n"


BRIDGED = _bridge_if(
    "IF-001", interface_from_external='"B-01"', bridged_by='["DA-001"]'
)
COINCIDENT = _bridge_if(
    "IF-002",
    interface_to_external='"B-01"',
    coincident='"The report the adopter reads IS the outcome they asked for."',
)
NEITHER = _bridge_if("IF-003", interface_from_external='"B-01"')


@pytest.fixture(scope="module")
def bridge_project(tmp_path_factory):
    root = tmp_path_factory.mktemp("bridge")
    proc = run_py([SCRIPTS / "bootstrap.py", "--dest", root], cwd=root)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    make_minimal_project(root)
    req = root / "docs" / "requirements"
    (req / "external.toml").write_text(BRIDGE_FRAME, encoding="utf-8")
    (req / "assumptions.toml").write_text(BRIDGE_ASSUMPTION, encoding="utf-8")
    return root


# The blank form every adopter is scaffolded: its only rows are the `-000`
# examples, so the file exists and the tier is still not adopted.
BLANK_ASSUMPTIONS = (KIT / "registries" / "assumptions.template.toml").read_text(
    encoding="utf-8"
)


def _bridge_run(root, *blocks, assumptions=BRIDGE_ASSUMPTION):
    """`--strict` over exactly `blocks` as the interface registry, beside
    `assumptions` as the assumptions registry (None: no registry at all).
    Written every run, because the module's cases share one scaffold."""
    req = root / "docs" / "requirements"
    _live_component(root)
    (req / "interfaces.toml").write_text(
        PARTY_HEADER + "\n".join(blocks), encoding="utf-8"
    )
    if assumptions is None:
        (req / "assumptions.toml").unlink(missing_ok=True)
    else:
        (req / "assumptions.toml").write_text(assumptions, encoding="utf-8")
    record_ids(root)
    return run_py(["scripts/trace.py", "--strict"], cwd=root)


def _bridge_lines(stdout):
    """Every line the bridging rule could have written: it names an interface
    and one of the two cells."""
    return [
        line
        for line in stdout.splitlines()
        if "IF-00" in line and ("BridgedBy" in line or "Coincident" in line)
    ]


def test_a_bridged_and_a_coincident_boundary_interface_pass_silently(bridge_project):
    proc = _bridge_run(bridge_project, BRIDGED, COINCIDENT)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert _bridge_lines(proc.stdout) == [], proc.stdout


def test_a_boundary_interface_with_neither_is_one_advisory_naming_it(bridge_project):
    proc = _bridge_run(bridge_project, BRIDGED, COINCIDENT, NEITHER)
    # Reported, never gated: the strict run still passes.
    assert proc.returncode == 0, proc.stdout + proc.stderr
    lines = _bridge_lines(proc.stdout)
    assert len(lines) == 1, lines
    assert lines[0].startswith("WARNING (advisory)"), lines
    assert "IF-003" in lines[0], lines


@pytest.mark.parametrize(
    "assumptions", [BLANK_ASSUMPTIONS, None], ids=["blank-form", "no-registry"]
)
def test_no_boundary_interface_is_judged_until_the_tier_is_adopted(
    bridge_project, assumptions
):
    # Beside the blank form or no registry at all, the whole rule is vacuous:
    # the seam that is one advisory beside a real assumption row, and the one
    # whose undeclared bridging assumption fails there (the cases on either
    # side), both pass silently. Before adoption every named assumption is
    # necessarily undeclared, so a surviving failure would be the worklist
    # again under another name. The requirement side's adoption rule: a repo
    # that never adopts the tier is never asked.
    dangling = _bridge_if(
        "IF-005", interface_to_external='"B-01"', bridged_by='["DA-404"]'
    )
    proc = _bridge_run(
        bridge_project, COINCIDENT, NEITHER, dangling, assumptions=assumptions
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert _bridge_lines(proc.stdout) == [], proc.stdout


def test_an_undeclared_bridging_assumption_fails_the_strict_run_naming_the_interface(
    bridge_project,
):
    dangling = _bridge_if(
        "IF-005", interface_to_external='"B-01"', bridged_by='["DA-001", "DA-404"]'
    )
    proc = _bridge_run(bridge_project, BRIDGED, COINCIDENT, dangling)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    lines = _bridge_lines(proc.stdout)
    assert len(lines) == 1, lines
    assert lines[0].startswith("FINDING (interface)"), lines
    assert "IF-005" in lines[0] and "DA-404" in lines[0], lines


def test_an_internal_interface_is_not_judged(bridge_project):
    # No tie-back, so no crossing is realized: neither cell is asked for, and
    # even a bridging assumption nobody declared is not read. The SAME cell on a
    # boundary seam fails (the case above), so this silence is scope, not a
    # rule that reads nothing.
    internal = _bridge_if("IF-004", bridged_by='["DA-404"]')
    bare = _bridge_if("IF-006")
    proc = _bridge_run(bridge_project, BRIDGED, internal, bare)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert _bridge_lines(proc.stdout) == [], proc.stdout


def test_a_requirement_reference_on_an_interface_is_still_refused(bridge_project):
    # The requirement a seam answers stays derived through its owner: bridging
    # adds no requirement cell, and the retired one is still the wrong shape.
    with_req = BRIDGED + 'req_refs = ["SR-001"]\n'
    proc = _bridge_run(bridge_project, with_req, COINCIDENT)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    report = _report(bridge_project)
    assert "carries the retired `req_refs` cell (set on IF-001)" in report, report
    assert _bridge_lines(proc.stdout) == [], proc.stdout


def test_the_interface_tier_ships_its_bridging_and_coincident_cells():
    """The bridging cell is a list of assumption ids under its column, among
    the carrier converter's reference columns; the coincident cell is the one
    the requirement tier carries too; the template's example interface row
    ships both."""
    carrier = load_script("spine_carrier")
    template = tomllib.loads(
        (KIT / "registries" / "interfaces.template.toml").read_text(encoding="utf-8")
    )
    example = template["interface"]["IF-000"]
    assert {"bridged_by", "coincident"} <= set(example), sorted(example)
    assert isinstance(example["bridged_by"], list), example["bridged_by"]
    assert {"bridged_by", "coincident"} <= set(carrier.REGISTRY_KEYS["IF-ID"])
    assert "coincident" in carrier.REGISTRY_KEYS["SR-ID"]
    assert carrier.REGISTRY_COLUMN["bridged_by"] == "BridgedBy"
    assert carrier.REGISTRY_COLUMN["coincident"] == "Coincident"
    assert "BridgedBy" in load_script("migrate_carrier").REF_COLS


# --- the IF-208 seam's hat half, through the delivered checker ----------------
# (SR-213, SR-214.) The rule tests in tests/test_trace_hats.py and
# tests/test_assumption_rules.py call `hat_findings` and `obstacle_hat_findings`
# directly, so they keep passing if the checker stops reading a hat's
# `speaks_for` or stops composing the obstacle rule. These cases drive
# `trace.py --strict` itself: each reference must become a strict `hat`
# finding, fail the run and be counted in the report. The needs move onto the
# TOML carrier so the stakeholder list exists beside them.

HAT_NEEDS = """
[stakeholder.STK-01]
name = "Adopting team"
description = "A team that adds the package to its own work."
party = "EXT-001"
status = "Accepted"

[need.SN-001]
status = "Accepted"
need = "Add two numbers."
why = "Demo."
priority = "M"
acceptance = "Adding one and two gives three."
stakeholder_refs = ["STK-01"]
"""


def _speaking_roster(stakeholder):
    return (
        "[hat.FIRST-RUN-ADOPTER]\n"
        'applies_when = "always"\n'
        'asks = "Can a new adopter complete this from the shipped guidance?"\n'
        'listens_for = "A requirement satisfiable only with undocumented '
        'knowledge."\n'
        'speaks_for = "{}"\n'.format(stakeholder)
    )


@pytest.fixture(scope="module")
def hat_project(tmp_path_factory):
    root = tmp_path_factory.mktemp("hats")
    proc = run_py([SCRIPTS / "bootstrap.py", "--dest", root], cwd=root)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    make_minimal_project(root)
    req = root / "docs" / "requirements"
    (req / "stakeholder-needs.md").unlink()
    (req / "stakeholder-needs.toml").write_text(HAT_NEEDS, encoding="utf-8")
    (req / "external.toml").write_text(BRIDGE_FRAME, encoding="utf-8")
    return root


def _hat_run(root, roster, assumption):
    """`--strict` with `roster` as the hats roster (None deletes it) and
    `assumption` as the whole assumptions registry."""
    req = root / "docs" / "requirements"
    hats_toml = req / "hats.toml"
    if roster is None:
        hats_toml.unlink(missing_ok=True)
    else:
        hats_toml.write_text(roster, encoding="utf-8")
    (req / "assumptions.toml").write_text(assumption, encoding="utf-8")
    record_ids(root)
    return run_py(["scripts/trace.py", "--strict"], cwd=root)


def _hat_findings(stdout):
    return [line for line in stdout.splitlines() if line.startswith("FINDING (hat)")]


def test_an_undeclared_speaks_for_fails_the_strict_checker_run(hat_project):
    proc = _hat_run(hat_project, _speaking_roster("STK-09"), BRIDGE_ASSUMPTION)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    found = _hat_findings(proc.stdout)
    assert len(found) == 1, proc.stdout
    assert "FIRST-RUN-ADOPTER" in found[0] and "STK-09" in found[0], found
    assert "| Hat findings | 1 |" in _report(hat_project)
    # The SAME roster voicing the declared stakeholder passes.
    ok = _hat_run(hat_project, _speaking_roster("STK-01"), BRIDGE_ASSUMPTION)
    assert ok.returncode == 0, ok.stdout + ok.stderr
    assert _hat_findings(ok.stdout) == [], ok.stdout


def test_an_obstacle_perspective_with_no_roster_fails_and_is_counted(hat_project):
    """Implements: TC-246"""
    obstacle = BRIDGE_ASSUMPTION + 'obstacle_hats = ["SECURITY"]\n'
    proc = _hat_run(hat_project, None, obstacle)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    found = _hat_findings(proc.stdout)
    assert len(found) == 1, proc.stdout
    assert "DA-001" in found[0] and "SECURITY" in found[0], found
    # No roster, and still summarized: the count and the listed finding both
    # reach the report, or a strict failure would stand with no summary line.
    report = _report(hat_project)
    assert "| Hat findings | 1 |" in report, report
    assert "## Declared perspectives" in report, report
    # An empty cell with no roster is not recorded, and fails nothing.
    ok = _hat_run(hat_project, None, BRIDGE_ASSUMPTION)
    assert ok.returncode == 0, ok.stdout + ok.stderr
    assert _hat_findings(ok.stdout) == [], ok.stdout
