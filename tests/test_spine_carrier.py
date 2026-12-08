"""The spine CARRIER's own contract (repo-lock D-5/D-6, SR-147).

WHY THIS MODULE EXISTS. The carrier's behaviours were tested wherever they
happened to be consumed — the vocabulary in `test_rule_sync`, the baseline reads
in `test_trajectory_staged`, the conversion in `test_migrate_carrier` — and the
adversarial review of the cutover found the predictable consequence: the TOML
arm's own edges had no home and so had no tests. Duplicate table ids were
covered; an explicitly empty value and a multi-line string were not, and most
functional fixtures deliberately run the LEGACY carrier
(`conftest.use_legacy_spine_carrier`), which left TOML behaviour leaning on this
repo's live registries — a moving target, and not a test.

So the properties the carrier CLAIMS are asserted here, against text, with no
scaffold: the claims are about parsing, and a fixture repo would only obscure
that.
"""

import tomllib

import pytest
from conftest import load_script

pytestmark = pytest.mark.smoke

sc = load_script("spine_carrier")

SR = "SR-ID"


def _write(tmp_path, text, name="system-requirements.toml"):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return path


# --- what the carrier turned from a check into a property ---------------------


def test_a_duplicate_id_is_a_PARSE_error_not_a_check(tmp_path):
    """Implements: TC-160"""
    # The id is the table key, and TOML forbids declaring one twice. This is the
    # first of the three rules the carrier absorbed; it must fail at the parse,
    # not somewhere downstream that might be skipped.
    path = _write(
        tmp_path,
        '[requirement.SR-001]\ntitle = "one"\n[requirement.SR-001]\ntitle = "two"\n',
    )
    with pytest.raises(SystemExit) as excinfo:
        sc.load(path, SR)
    assert "does not parse" in str(excinfo.value)


def test_a_ref_list_is_an_ARRAY_so_prose_cannot_become_an_orphan(tmp_path):
    """Implements: TC-160"""
    # The second rule: `SN-001 and SN-002` used to yield an orphan called `and`.
    path = _write(tmp_path, '[requirement.SR-001]\nsn_refs = ["SN-001", "SN-002"]\n')
    (row,) = sc.load(path, SR)
    assert row["SN-Refs"] == "SN-001;SN-002"


def test_an_ABSENT_key_is_absent_and_reads_as_empty_downstream(tmp_path):
    """Implements: TC-160"""
    # The third rule, and the one every consumer leans on: absent and empty
    # compare equal where it matters (`.get(col) or ""`) and stay
    # distinguishable where it does not (a key-set read).
    path = _write(tmp_path, '[requirement.SR-001]\ntitle = "T"\n')
    (row,) = sc.load(path, SR)
    assert "Rationale" not in row
    assert (row.get("Rationale") or "") == ""


# --- the edges the review found untested --------------------------------------


def test_an_EXPLICIT_empty_string_is_REFUSED_not_quietly_accepted(tmp_path):
    """`key = ""` is the third state the carrier exists to abolish.

    "An empty cell is an absent key" was true of machine-written files only: the
    converter omits an empty cell, but nothing stopped a HAND-authored
    `title = ""`, and TOML parses it happily. The row then came back with the
    key PRESENT and empty — so `.get(col) or ""` reads it as empty while a
    key-set check reads it as declared, and the two disagree about one cell.

    FAIL CLOSED: refused, naming the row and the key, rather than normalised
    away. Normalising would leave the file and the loaded row disagreeing about
    what the author wrote. (Operator ruling owed; this fork was never ruled.)

    Implements: TC-160
    """
    path = _write(tmp_path, '[requirement.SR-001]\ntitle = ""\nstatus = "Accepted"\n')
    with pytest.raises(SystemExit) as excinfo:
        sc.load(path, SR)
    message = str(excinfo.value)
    assert "SR-001" in message and "Title" in message and "EMPTY STRING" in message


def test_the_empty_refusal_names_EVERY_offending_cell(tmp_path):
    # One finding per cell, so a registry with several is fixed in one pass
    # rather than one refusal at a time.
    path = _write(
        tmp_path,
        '[requirement.SR-001]\ntitle = ""\nrationale = ""\n'
        '[requirement.SR-002]\narea = ""\n',
    )
    rows = sc.rows_seq_from_text(path.read_text(encoding="utf-8"), SR, ".toml")
    findings = sc.empty_value_findings(rows, SR)
    assert len(findings) == 3, findings
    assert {"SR-001", "SR-002"} == {f.split()[0] for f in findings}


def test_a_BASELINE_read_stays_permissive_about_empty_strings(tmp_path):
    """History is not editable, so the strict reader must not reach it.

    `rows_from_text` is what the baseline/two-tree reads go through, and a
    revision that predates the rule cannot be fixed by anyone. Refusing there
    would fail a check over a file nobody can edit — the opposite of the
    live-read case, where there IS a file to fix and a person to tell.

    Implements: TC-160
    """
    rows = sc.rows_from_text('[requirement.SR-001]\ntitle = ""\n', SR, ".toml")
    assert rows["SR-001"]["Title"] == ""


def test_a_MULTILINE_string_round_trips_including_its_newlines(tmp_path):
    # The prose cells are multi-line by nature; a reader that flattened or
    # truncated them would silently shorten accepted text.
    body = "First line.\nSecond line, with a # hash and an = sign.\nThird."
    path = _write(
        tmp_path,
        '[requirement.SR-001]\nrequirement = """{}"""\n'.format(body),
    )
    (row,) = sc.load(path, SR)
    assert row["Requirement"] == body


def test_a_multiline_cell_may_QUOTE_registry_syntax_without_becoming_it(tmp_path):
    # The counterexample that broke intake's line rewrite, asserted on the READ
    # side too: a cell containing `status = ...` and a `[table]` line is one
    # cell, not three declarations.
    body = 'status = literal prose\n[requirement.SR-999]\nkey = "value"'
    path = _write(
        tmp_path,
        '[requirement.SR-001]\nrequirement = """{}"""\nstatus = "Modified"\n'.format(
            body
        ),
    )
    (row,) = sc.load(path, SR)
    assert row["Requirement"] == body
    assert row["Status"] == "Modified"
    assert len(tomllib.loads(path.read_text(encoding="utf-8"))["requirement"]) == 1


# --- the loader preserves the FILE, not a projection of it --------------------


def test_the_live_loader_keeps_DUPLICATE_csv_ids_for_the_integrity_check(tmp_path):
    """Under the legacy carrier a duplicate id is still a check, not a parse
    error — so the loader must hand back both rows. Keying by id collapsed them,
    which destroyed the first thing `--strict-integrity` is required to fail on

    Implements: TC-160
    (SR-002)."""
    path = tmp_path / "system-requirements.csv"
    path.write_text(
        "SR-ID,Title,Status\nSR-001,one,Accepted\nSR-001,two,Accepted\n",
        encoding="utf-8",
    )
    rows = sc.load(path, SR)
    assert [r["Title"] for r in rows] == ["one", "two"]


def test_BOTH_homes_at_once_is_refused_rather_than_resolved(tmp_path):
    """Implements: TC-160"""
    _write(tmp_path, '[requirement.SR-001]\ntitle = "T"\n')
    (tmp_path / "system-requirements.csv").write_text(
        "SR-ID,Title\nSR-001,T\n", encoding="utf-8"
    )
    with pytest.raises(SystemExit) as excinfo:
        sc.load(tmp_path / "system-requirements.toml", SR)
    assert "BOTH carriers" in str(excinfo.value)


def test_resolve_does_not_mangle_a_MULTI_DOT_filename(tmp_path):
    """Implements: TC-160"""
    # `Path.with_suffix` treats everything after the LAST dot as the suffix, so
    # `system-requirements.template.toml` resolved to `system-requirements.toml`
    # — a different file, silently.
    live = _write(
        tmp_path, "[requirement.SR-000]\n", "system-requirements.template.toml"
    )
    other = _write(tmp_path, "[requirement.SR-001]\n", "system-requirements.toml")
    assert sc.resolve(live) == live
    assert sc.resolve(other) == other


# --- the schema of record -----------------------------------------------------


def test_every_tier_schema_key_is_one_the_carrier_can_map():
    """Implements: TC-160"""
    # SPINE_TIER_KEYS is the anchor test_dogfood_sync checks the template and the
    # live registry against; a key it states that SPINE_COLUMN cannot map would
    # be a cell the loader silently drops.
    assert sc.SPINE_TIER_KEYS  # non-vacuous
    for id_col, keys in sc.SPINE_TIER_KEYS.items():
        assert id_col in sc.SPINE_TABLE, id_col
        assert keys, id_col
        assert len(set(keys)) == len(keys), id_col
        for key in keys:
            assert key in sc.SPINE_COLUMN, (id_col, key)


# --- batch-2: the off-spine registries (repo-lock §8.1) -----------------------


def test_the_vocabulary_unions_without_redefining_a_shared_column():
    """D-3 rules that a column name means ONE thing repo-wide, which is what
    lets spine and batch-2 share a single map. `Title`, `Status`, `Tier` and
    `Notes` appear in registries on both sides; if either half redefined one,
    the union would silently take whichever half was applied second."""
    for key in set(sc.SPINE_COLUMN) & set(sc.OFFSPINE_COLUMN):
        assert sc.SPINE_COLUMN[key] == sc.OFFSPINE_COLUMN[key], key
    assert sc.REGISTRY_COLUMN == dict(sc.SPINE_COLUMN, **sc.OFFSPINE_COLUMN)
    # ...and no two keys map onto one column, which would make the inverse
    # ambiguous and the round-trip unprovable.
    assert len(set(sc.REGISTRY_COLUMN.values())) == len(sc.REGISTRY_COLUMN)


def test_an_open_items_registry_that_does_not_parse_is_absent_never_empty(tmp_path):
    """The false pass this whole rule exists for: `{}` on a DECISION QUEUE
    reads as "no open items", so an unreadable registry would publish "nothing

    Implements: TC-160
    is waiting on the operator" and every gate would keep passing."""
    p = tmp_path / "open-items.toml"
    p.write_text('[open_item.OI-1]\ntitle = "unterminated\n', encoding="utf-8")
    assert sc.rows_from_toml(p.read_text(encoding="utf-8"), "OI-ID") is None
    with pytest.raises(SystemExit) as exc:
        sc.load(p, "OI-ID")
    assert "does not parse" in str(exc.value)
    assert "open-items.toml" in str(exc.value), "the refusal names the file"


def test_an_absent_registry_is_still_an_empty_list(tmp_path):
    """Implements: TC-160"""
    # ...and the other side of that fork stays cheap: a repo carrying no
    # decisions renders a view rather than failing.
    assert sc.load(tmp_path / "open-items.toml", "OI-ID") == []
    assert sc.load(tmp_path / "agents.toml", "Id") == []


def test_an_unquoted_dotted_id_is_refused_rather_than_read_as_a_table(tmp_path):
    """`[agent.ANTHROPIC-OPUS-4.8]` written BARE is valid TOML declaring nested
    tables, so the file parses and the row's real id is simply gone — replaced
    by `ANTHROPIC-OPUS-4` whose one 'cell' is a sub-table. Fail-closed, for
    `empty_value_findings`' reason: the fix is a two-character edit the author
    must make, and repairing it silently would leave the file and the loaded

    Implements: TC-160
    registry disagreeing about what it says."""
    p = tmp_path / "agents.toml"
    p.write_text('[agent.ANTHROPIC-OPUS-4.8]\nfamily = "ANTHROPIC"\n', encoding="utf-8")
    findings = sc.nested_table_findings(p.read_text(encoding="utf-8"), "Id")
    assert findings and "must be QUOTED" in findings[0]
    with pytest.raises(SystemExit) as exc:
        sc.load(p, "Id")
    assert "QUOTED" in str(exc.value)


def test_the_quoted_form_loads_clean(tmp_path):
    # The guard must not fire on the shape the converter actually writes.
    p = tmp_path / "agents.toml"
    p.write_text(
        '[agent."ANTHROPIC-OPUS-4.8"]\nfamily = "ANTHROPIC"\ntier = "strong"\n',
        encoding="utf-8",
    )
    assert sc.nested_table_findings(p.read_text(encoding="utf-8"), "Id") == []
    rows = sc.load(p, "Id")
    assert [r["Id"] for r in rows] == ["ANTHROPIC-OPUS-4.8"]
    assert rows[0]["Family"] == "ANTHROPIC"  # the key -> column vocabulary


def test_both_carriers_at_once_is_refused_for_the_new_registries(tmp_path):
    """Implements: TC-160"""
    # The dual-home refusal is the rule that makes a half-finished migration
    # visible; it must cover the registries the migration just moved.
    (tmp_path / "agents.toml").write_text("", encoding="utf-8")
    (tmp_path / "agents.csv").write_text("Id\n", encoding="utf-8")
    with pytest.raises(SystemExit) as exc:
        sc.resolve(tmp_path / "agents.toml")
    assert "BOTH carriers" in str(exc.value)


# --- drafted-ness: the field the whole SN tier's maturity rides on ------------


def test_draft_need_ids_reads_STATUS_and_nothing_else():
    """The coverage hole the status unification found, closed.

    `draft_need_ids` / `is_draft_need` own the SN tier's maturity — the derived
    gate drops to DevStg-Below while any need is drafted, so this predicate is
    the whole rung — and this module had ZERO direct tests of it. It was proved
    only sideways, through `test_check_docs` and `test_rule_sync`, which is how
    the field managed to be spelled three different ways
    (`docs/plans/2026-08-16-registry-status-unification.md` §4.4).

    Implements: TC-160
    """
    needs = [
        {"id": "SN-001", "status": "Drafted"},
        {"id": "SN-002", "status": "Accepted"},
        {"id": "SN-003", "status": "Modified"},
    ]
    assert sc.draft_need_ids(needs) == {"SN-001"}

    # `Modified` is amended-and-unsigned, NOT drafted: an amended need keeps the
    # maturity it was signed at until the sitting re-signs it. Reading it as a
    # draft would drop the derived gate on every amendment.
    assert sc.is_draft_need({"id": "SN-003", "status": "Modified"}) is False

    # The RETIRED spelling must not answer. This is the mutation the migration
    # turns on: while the fallback stood, `kind = "draft"` returned True here,
    # so this line fails against the pre-step-4 selector and against any future
    # re-introduction of a second field for one axis.
    assert sc.is_draft_need({"id": "SN-004", "kind": "draft"}) is False

    # An absent cell is not a maturity. A reader must not invent one — the
    # missing key is a SCHEMA finding upstream, not a draft row here.
    assert sc.draft_need_ids([{"id": "SN-005"}]) == set()

    # CASING IS NOT A MATURITY (2026-08-18). This line used to assert the
    # OPPOSITE — "the word is closed and case-sensitive", so `drafted` was "an
    # unrecognized value" — and that reading was wrong in the unsafe direction:
    # an unrecognized value here does not report anything, it returns False, and
    # False on this predicate means ACCEPTED. A mis-cased need silently floated
    # the derived gate up, which is the one failure `is_draft_need`'s own
    # docstring says this tier can least afford. The other three spine tiers
    # already lower the cell before comparing (`trace.is_drafted`/`is_accepted`/
    # `is_modified`, the one Status-casing rule of process.md §4), so this is the
    # SN tier joining them rather than a new leniency. Closure is still enforced
    # — by `trace.enum_integrity_findings` over `ENUM_FIELDS["SN"]`, which
    # REPORTS an out-of-vocabulary word instead of silently reading it as a
    # maturity — and that is the right instrument for it.
    assert sc.is_draft_need({"id": "SN-006", "status": "drafted"}) is True
    assert sc.is_draft_need({"id": "SN-007", "status": "  DRAFTED  "}) is True
    # Case-insensitive, not substring- or prefix-insensitive: a different word is
    # still a different word.
    assert sc.is_draft_need({"id": "SN-008", "status": "draft"}) is False
    assert sc.draft_need_ids(
        [{"id": "SN-009", "status": "accepted"}, {"id": "SN-010", "status": "drafted"}]
    ) == {"SN-010"}


def test_legacy_markdown_draftness_survives_the_field_it_moved_to():
    """Section-as-state still answers, through `status` now.

    The legacy carrier had no maturity FIELD; it had a heading. The reader
    translates that at the boundary, and this pins the translation — because the
    failure mode when it is missing is silent and upward: every drafted need in
    an un-migrated repo reads as accepted and the derived gate RISES.
    """
    text = (
        "## Core needs\n\n| SN-ID | Need | Priority | Acceptance |\n|---|---|---|---|\n"
        "| SN-001 | accepted | M | x |\n\n"
        "## Draft needs (unaccepted)\n\n"
        "| SN-ID | Need | Priority | Acceptance |\n|---|---|---|---|\n"
        "| SN-050 | not yet | M | x |\n"
    )
    needs = sc.needs_from_markdown(text)
    assert {n["id"]: n["status"] for n in needs} == {
        "SN-001": "Accepted",
        "SN-050": "Drafted",
    }
    assert sc.draft_need_ids(needs) == {"SN-050"}
    # ...and the whole-text entry point agrees, over both carriers.
    assert sc.draft_ids_from_text(text, ".md") == {"SN-050"}
    assert sc.draft_ids_from_text(
        '[need.SN-050]\nstatus = "Drafted"\nneed = "n"\n', ".toml"
    ) == {"SN-050"}


def test_draft_ids_take_the_carrier_from_the_file_not_the_text():
    """The draft scan is chosen by the file's suffix, never by sniffing its text.

    A TOML needs file that is empty or holds only comments parses to nothing,
    exactly like a markdown file of headings; sniffed, it read as markdown, and
    `## Draft needs` followed by a commented need id drafted a need the file
    never declared. The needs loader and the id universe already take the
    carrier from the file; this is the third reader of the same file and must
    agree with them.
    """
    comment_only = "## Draft needs\n# SN-005 is planned, not yet written\n"
    assert sc.draft_ids_from_text(comment_only, ".toml") == set()
    assert sc.draft_ids_from_text("", ".toml") == set()
    # The same text under the markdown carrier keeps section-as-state.
    assert sc.draft_ids_from_text(comment_only, ".md") == {"SN-005"}
    # The other direction: a markdown file whose text happens to parse as TOML
    # with a need table is still read by its headings, not by the missing field.
    md_parses = "## Draft needs\n[need.SN-009]\n"
    assert tomllib.loads(md_parses) == {"need": {"SN-009": {}}}
    assert sc.draft_ids_from_text(md_parses, ".md") == {"SN-009"}


def test_draft_ids_refuse_a_toml_text_that_does_not_parse_and_an_unknown_carrier():
    """A needs file that cannot be read has no answer to give, so it gets none.

    Falling back to the heading scan would choose the carrier from the text
    again, and it is not safe in either direction: malformed TOML with a need
    id and no markdown draft heading scans to "no drafts", every need then reads
    as accepted, and the derived stage RISES on a file nobody could read. The
    stage derivation does not re-read the needs through the refusing loader
    afterwards, so the refusal has to be here.
    """
    broken = '[need.SN-007]\nstatus = "Drafted"\nneed = "unterminated\n'
    with pytest.raises(ValueError, match=r"\.toml.*does not parse"):
        sc.draft_ids_from_text(broken, ".toml")
    # A carrier the needs tier does not have is a caller's mistake, named rather
    # than quietly read as one of the two it does have.
    with pytest.raises(ValueError, match=r"'\.csv'"):
        sc.draft_ids_from_text("SN-001\n", ".csv")
    with pytest.raises(ValueError, match="None"):
        sc.draft_ids_from_text("## Draft needs\nSN-001\n", None)


# --- the needs readers take the carrier from the file too (TC-272) -------------
# `needs_from_text` used to pick the carrier by sniffing: a TOML text that parsed
# to no need table and never spelled `need.` was re-read as MARKDOWN, so a table
# row sitting inside a TOML string (or any text that happened to look like one)
# became a need the file never declared, and a TOML file that did not parse at
# all was read as markdown instead of refused. Every caller holds the file it
# read, so every caller now passes its carrier.

_COMMENT_ONLY_TOML = "# Needs are written below once drafted, e.g. SN-005.\n"
# A valid TOML needs file with no need table and no `need.` in it, whose one
# stakeholder description carries a markdown table row: sniffed, it read as the
# markdown carrier and yielded SN-005 as an accepted Must need.
_TABLE_IN_A_STRING = (
    "[stakeholder.STK-01]\n"
    'name = "Owner"\n'
    'description = """\n'
    "| SN-005 | a need nobody declared | nobody | M | later |\n"
    '"""\n'
)
_UNPARSEABLE = '[need.SN-007]\nstatus = "Drafted"\nneed = "unterminated\n'


def test_needs_from_text_takes_the_carrier_from_the_file_not_the_text():
    """Under `.toml` a text yields only its need tables; under `.md` the tables
    are read as they always were; an unparseable `.toml` and an unknown carrier
    raise rather than being read by a guess.

    The comment-only case passed before the fix too (it spells no table row, so
    the markdown fallback found nothing); the table-in-a-string case is the one
    the sniff misread.

    Implements: TC-272
    """
    for text in (_COMMENT_ONLY_TOML, _TABLE_IN_A_STRING, ""):
        assert sc.needs_from_text(text, ".toml") == [], text
    assert [n["id"] for n in sc.needs_from_text(_TABLE_IN_A_STRING, ".md")] == [
        "SN-005"
    ]
    with pytest.raises(ValueError, match=r"\.toml.*does not parse"):
        sc.needs_from_text(_UNPARSEABLE, ".toml")
    with pytest.raises(ValueError, match=r"'\.csv'"):
        sc.needs_from_text("| SN-001 | x | y | M | z |\n", ".csv")


def test_needs_or_refuse_names_the_file_it_cannot_read(tmp_path):
    """Implements: TC-272"""
    path = tmp_path / "stakeholder-needs.toml"
    with pytest.raises(SystemExit, match="stakeholder-needs.toml.*does not parse"):
        sc.needs_or_refuse(path, _UNPARSEABLE)
    assert sc.needs_or_refuse(path, _TABLE_IN_A_STRING) == []


def test_every_needs_text_caller_takes_the_carrier_from_the_file(tmp_path):
    """The README floor (`check_docs`) and the acceptance view's need prose
    (`trace._sn_prose`) read no need out of a TOML needs file that declares
    none, and the README floor refuses an unparseable one by name. The
    snapshot's history reader is driven over git in
    `tests/test_snapshot_readers.py`.

    Implements: TC-272
    """
    check_docs = load_script("check_docs")
    trace = load_script("trace")
    reg = tmp_path / "stakeholder-needs.toml"
    reg.write_text(_TABLE_IN_A_STRING, encoding="utf-8")
    _all_ids, must_should = check_docs._registry_needs(reg)
    assert must_should == set()
    assert trace._sn_prose(_TABLE_IN_A_STRING, ".toml") == {}
    reg.write_text(_UNPARSEABLE, encoding="utf-8")
    with pytest.raises(SystemExit, match="stakeholder-needs.toml"):
        check_docs._registry_needs(reg)


_MD_NEEDS = (
    "## Core needs\n\n| SN-ID | Need | Why | Priority | Acceptance |\n"
    "|---|---|---|---|---|\n| SN-001 | a need | matters | M | works |\n\n"
    "## Drafted\n\n| SN-ID | Need | Why | Priority | Acceptance |\n"
    "|---|---|---|---|---|\n| SN-002 | b need | m | S | w |\n"
)


def test_the_one_need_tier_loader_reads_each_tier_under_its_own_carriers(tmp_path):
    """The one need-tier loader reads the needs file under either need carrier
    (markdown: today's columns, status off the section, no stakeholder tier);
    the tier text reader reads each carrier's text; and the needs file's tiers
    take the need carriers while every other tier takes the row carriers.

    Implements: TC-272"""
    toml = tmp_path / "stakeholder-needs.toml"
    markdown = tmp_path / "stakeholder-needs.md"
    assert sc.load_need_tier(toml, "SN-ID") == []
    markdown.write_text(_MD_NEEDS, encoding="utf-8")
    needs = sc.load_need_tier(toml, "SN-ID")
    assert [(r["SN-ID"], r["Status"], r["Need"]) for r in needs] == [
        ("SN-001", "Accepted", "a need"),
        ("SN-002", "Drafted", "b need"),
    ]
    assert sc.load_need_tier(toml, "STK-ID") == []
    assert sc.tier_rows_from_text(_MD_NEEDS, "SN-ID", ".md")["SN-002"] == needs[1]
    assert sc.tier_rows_from_text(_MD_NEEDS, "STK-ID", ".md") == {}
    markdown.unlink()
    toml.write_text(
        '[stakeholder.STK-01]\nname = "Op"\nstatus = "Accepted"\n\n'
        '[need.SN-003]\nneed = "n"\nstatus = "Accepted"\n',
        encoding="utf-8",
    )
    assert [r["SN-ID"] for r in sc.load_need_tier(toml, "SN-ID")] == ["SN-003"]
    assert [r["STK-ID"] for r in sc.load_need_tier(toml, "STK-ID")] == ["STK-01"]
    assert list(sc.tier_rows_from_text(toml.read_text(), "STK-ID", ".toml")) == [
        "STK-01"
    ]
    assert (
        sc.tier_rows_from_text("SR-ID,Title\nSR-001,t\n", "SR-ID", ".csv")["SR-001"][
            "Title"
        ]
        == "t"
    )
    needs_file = "docs/requirements/stakeholder-needs.toml"
    for col in ("SN-ID", "STK-ID"):
        assert sc.tier_carriers(needs_file, col) == [
            needs_file,
            "docs/requirements/stakeholder-needs.md",
        ]
    rows_file = "docs/requirements/system-requirements.toml"
    assert sc.tier_carriers(rows_file, "SR-ID") == [
        rows_file,
        "docs/requirements/system-requirements.csv",
    ]


# --- the read surface each requestor crosses (TC-160) --------------------------
# Every spine reader joins the carrier through these few answers, so each is
# pinned here against text and a temporary directory rather than through the
# requestor that happens to use it.


def test_the_reader_runs_no_git_reads_no_command_line_and_writes_nothing():
    """The carrier is pure: it imports only the standard library's text, path
    and TOML modules and the shared kernel, never a process, argument or system
    module, and holds no call that writes a file or starts a process, so the
    only files it touches are the registries it resolves and reads.

    Implements: TC-160
    """
    import ast
    from pathlib import Path

    tree = ast.parse(Path(sc.__file__).read_text(encoding="utf-8"))
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported |= {alias.name.split(".")[0] for alias in node.names}
        elif isinstance(node, ast.ImportFrom):
            imported.add((node.module or "").split(".")[0])
    assert imported <= {"csv", "re", "io", "os", "tomllib", "pathlib", "kitlib"}, (
        imported
    )
    called = {
        node.func.attr
        for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
    }
    assert not called & {"write_text", "write_bytes", "system", "popen", "run"}, called
    assert "open" not in {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}


def test_reading_a_populated_tree_changes_no_file_and_starts_no_process(
    tmp_path, monkeypatch
):
    """The read-only promise driven, not only scanned for: every reader of the
    carrier runs over a populated tree, under both row carriers and the need
    carriers, with every way of starting a process patched to fail, and the
    tree's listing and every file's bytes are the same afterwards.

    Implements: TC-160
    """
    import os
    import subprocess

    def refuse(*args, **kwargs):
        raise AssertionError("the carrier started a process: {!r}".format(args))

    req = tmp_path / "docs" / "requirements"
    req.mkdir(parents=True)
    (req / "system-requirements.toml").write_text(
        '[requirement.SR-000]\ntitle = "example"\nstatus = "Drafted"\n'
        '[requirement.SR-001]\ntitle = "one"\nstatus = "Accepted"\nphase = 2\n',
        encoding="utf-8",
    )
    (req / "low-level-requirements.csv").write_text(
        "LLR-ID,SR-Refs,Title,Status\nLLR-001,SR-001,a row,Drafted\n",
        encoding="utf-8",
    )
    (req / "stakeholder-needs.toml").write_text(
        '[need.SN-000]\nneed = "example"\nstatus = "Drafted"\n'
        '[need.SN-001]\nneed = "a need"\nstatus = "Accepted"\n',
        encoding="utf-8",
    )
    (req / "open-items.toml").write_text(
        '[open_item.OI-001]\ntitle = "a question"\nstatus = "pending"\n',
        encoding="utf-8",
    )

    def snapshot():
        return {
            str(p.relative_to(tmp_path)): p.read_bytes()
            for p in sorted(tmp_path.rglob("*"))
            if p.is_file()
        }, sorted(str(p.relative_to(tmp_path)) for p in tmp_path.rglob("*"))

    before = snapshot()
    monkeypatch.setattr(subprocess, "Popen", refuse)
    monkeypatch.setattr(os, "system", refuse)
    monkeypatch.setattr(os, "popen", refuse)
    srs = req / "system-requirements.toml"
    assert [r["SR-ID"] for r in sc.load(srs, SR)] == ["SR-000", "SR-001"]
    assert [
        r["SR-ID"] for r in sc.load(req / "system-requirements.csv", SR, False)
    ] == ["SR-001"]
    assert sc.load(req / "low-level-requirements.toml", "LLR-ID")[0]["Status"] == (
        "Drafted"
    )
    assert sc.resolve(req / "low-level-requirements.toml").name == (
        "low-level-requirements.csv"
    )
    assert sc.resolve(req / "test-cases.toml") is None
    assert sc.load(req / "test-cases.toml", "TC-ID") == []
    assert sc.columns(srs, SR)
    assert sc.load_needs(req / "stakeholder-needs.md")
    assert sc.load_need_tier(req / "stakeholder-needs.toml", "SN-ID", False)
    assert [n["id"] for n in sc.needs_for_root(tmp_path)] == ["SN-001"]
    assert sc.load(req / "open-items.toml", "OI-ID")
    assert sc.status_cells(srs.read_text(encoding="utf-8"))
    assert before == snapshot()


def test_the_live_loader_keeps_file_order_and_the_examples_unless_asked_to_drop_them(
    tmp_path,
):
    """The live loader hands back every row in file order, the inert example
    included, unless its caller asks for the examples left out; the text reader
    keeps them too; and a value the TOML carrier types reads as the cell text
    the legacy carrier held.

    Implements: TC-160
    """
    path = _write(
        tmp_path,
        '[requirement.SR-002]\ntitle = "second"\nphase = 5\n'
        '[requirement.SR-000]\ntitle = "example"\n'
        '[requirement.SR-001]\ntitle = "first"\n',
    )
    assert [r[SR] for r in sc.load(path, SR)] == ["SR-002", "SR-000", "SR-001"]
    kept = sc.load(path, SR, keep_examples=False)
    assert [r[SR] for r in kept] == ["SR-002", "SR-001"]
    assert kept[0]["Phase"] == "5"
    text = path.read_text(encoding="utf-8")
    assert sorted(sc.rows_from_text(text, SR, ".toml")) == [
        "SR-000",
        "SR-001",
        "SR-002",
    ]


def test_resolve_names_the_live_carrier_under_either_suffix_or_none(tmp_path):
    """A registry named under either suffix resolves to the carrier that
    exists, or to none when neither does; the need carriers are searched only
    when asked for; the stem and both carrier paths are derived from the name.

    Implements: TC-160
    """
    toml = tmp_path / "system-requirements.toml"
    assert sc.resolve(toml) is None
    legacy = tmp_path / "system-requirements.csv"
    legacy.write_text("SR-ID,Title\nSR-001,T\n", encoding="utf-8")
    assert sc.resolve(toml) == legacy
    assert sc.resolve(legacy) == legacy
    assert sc.stem("docs/requirements/system-requirements.toml") == (
        "docs/requirements/system-requirements"
    )
    assert sc.carriers("docs/requirements/system-requirements.csv") == [
        "docs/requirements/system-requirements.toml",
        "docs/requirements/system-requirements.csv",
    ]
    needs = tmp_path / "stakeholder-needs.toml"
    markdown = tmp_path / "stakeholder-needs.md"
    markdown.write_text("## Core needs\n", encoding="utf-8")
    assert sc.resolve(needs) is None, "the row carriers never name a markdown file"
    assert sc.resolve(needs, sc.NEED_CARRIERS) == markdown


def test_status_cells_and_the_text_readers_answer_none_for_toml_that_does_not_parse():
    """A TOML text's status cells come keyed by row id across every table, or
    across the tables named; and the status reader and both row text readers
    answer none, never an empty answer, for text that does not parse.

    Implements: TC-160
    """
    text = (
        '[need.SN-001]\nstatus = "Drafted"\nneed = "n"\n'
        '[stakeholder.STK-01]\nname = "Owner"\nstatus = "Accepted"\n'
        '[stakeholder.STK-02]\nname = "No status"\n'
    )
    assert sc.status_cells(text) == {"SN-001": "Drafted", "STK-01": "Accepted"}
    assert sc.status_cells(text, tables=("stakeholder",)) == {"STK-01": "Accepted"}
    broken = '[requirement.SR-001]\ntitle = "unterminated\n'
    assert sc.status_cells(broken) is None
    assert sc.rows_from_text(broken, SR, ".toml") is None
    assert sc.rows_seq_from_text(broken, SR, ".toml") is None


def test_the_need_tier_reads_through_either_carrier_and_refuses_an_unreadable_one(
    tmp_path,
):
    """No needs when the registry is absent, the legacy markdown tables when
    that carrier is live, the TOML tables when it is, and a refusal naming the
    file when a TOML carrier does not parse.

    Implements: TC-160
    """
    toml = tmp_path / "stakeholder-needs.toml"
    assert sc.load_needs(toml) == []
    markdown = tmp_path / "stakeholder-needs.md"
    markdown.write_text(
        "## Core needs\n\n| SN-ID | Need | Why | Priority | Acceptance |\n"
        "|---|---|---|---|---|\n| SN-001 | a need | matters | M | works |\n",
        encoding="utf-8",
    )
    assert [n["id"] for n in sc.load_needs(toml)] == ["SN-001"]
    markdown.unlink()
    toml.write_text(
        '[need.SN-002]\nstatus = "Accepted"\nneed = "n"\n', encoding="utf-8"
    )
    assert [n["id"] for n in sc.load_needs(toml)] == ["SN-002"]
    toml.write_text(_UNPARSEABLE, encoding="utf-8")
    with pytest.raises(SystemExit, match="stakeholder-needs.toml.*does not parse"):
        sc.load_needs(toml)


def test_the_folded_needs_are_the_core_four_in_id_order_without_examples_or_emphasis(
    tmp_path,
):
    """A folded need is its id and its four core cells; the folded needs, read
    from the registry's path or from the repository root, leave out the example
    need, strip markdown emphasis and come in id order.

    Implements: TC-160
    """
    reg = tmp_path / "docs" / "requirements"
    reg.mkdir(parents=True)
    (reg / "stakeholder-needs.toml").write_text(
        '[need.SN-002]\nstatus = "Accepted"\nneed = "the **second** need"\n'
        'why = "`why`"\npriority = "S"\nacceptance = "a"\n'
        '[need.SN-000]\nstatus = "Accepted"\nneed = "example"\n'
        '[need.SN-001]\nstatus = "Drafted"\nneed = "first"\n',
        encoding="utf-8",
    )
    folded = sc.folded_needs(reg / "stakeholder-needs.toml")
    assert folded == [
        {"id": "SN-001", "need": "first", "why": "", "priority": "", "acceptance": ""},
        {
            "id": "SN-002",
            "need": "the second need",
            "why": "why",
            "priority": "S",
            "acceptance": "a",
        },
    ]
    assert sc.needs_for_root(tmp_path) == folded
    assert sc.folded({"id": "SN-9", "need": "n", "status": "Drafted", "x": "y"}) == {
        "id": "SN-9",
        "need": "n",
        "why": "",
        "priority": "",
        "acceptance": "",
    }
