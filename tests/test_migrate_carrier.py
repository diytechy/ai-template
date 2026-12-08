"""The OI-12 carrier converter: `.md` + `.csv` registries -> one TOML carrier.

The conversion's whole claim is that it is LOSSLESS, so the tests that matter
are the ones proving the loss detector can actually fail. A round-trip check
that cannot report a dropped cell is worth nothing, and a pass from it would
be exactly the "a pass never hides a skipped check" failure SN-008 forbids —
so every corruption class is driven here, not just the happy path.

Implements: TC-159
"""

import subprocess
import sys
import tomllib

import pytest
from conftest import ROOT, SCRIPTS, load_script, pin_autocrlf

pytestmark = pytest.mark.smoke

mc = load_script("migrate_carrier")

HEADER = ["SR-ID", "Title", "Requirement", "SN-Refs", "Phase", "Permutations"]
ROW = {
    "SR-ID": "SR-001",
    "Title": "Addition",
    "Requirement": "The system shall add two numbers.",
    "SN-Refs": "SN-001 SN-002",
    "Phase": "3",
    "Permutations": "",
}


def _expected(rows, header=HEADER, id_col="SR-ID"):
    return {
        (r.get(id_col) or "").strip(): {
            mc.KEY.get(c, c): (r.get(c) or "").strip()
            for c in header
            if c != id_col and (r.get(c) or "").strip()
        }
        for r in rows
    }


def _convert(rows=None):
    rows = rows or [ROW]
    text = mc.rows_to_toml("requirement", "SR-ID", rows, HEADER)
    return text, _expected(rows)


def test_a_clean_conversion_reports_nothing():
    text, expected = _convert()
    assert mc.compare("f", "requirement", expected, text) == []


def test_the_emitted_toml_parses_and_keys_on_the_prefixed_id():
    text, _ = _convert()
    parsed = tomllib.loads(text)
    # `[requirement.SR-001]` — bare key, prefix retained. The prefix is what
    # ~6,400 hand-authored citations grep for, so the registry has to stay
    # findable by the same token every commit message and log entry uses.
    assert list(parsed["requirement"]) == ["SR-001"]
    assert "[requirement.SR-001]" in text


def test_refs_become_a_typed_array_and_phase_an_int():
    text, _ = _convert()
    row = tomllib.loads(text)["requirement"]["SR-001"]
    # The typed array is what retires refs()'s split-on-whitespace rule, and
    # with it the `SN-001 and SN-002` -> "`and` is an orphan" defect.
    assert row["sn_refs"] == ["SN-001", "SN-002"]
    assert row["phase"] == 3 and isinstance(row["phase"], int)


def test_an_empty_cell_becomes_an_absent_key_not_an_empty_string():
    text, _ = _convert()
    # "unset" and "set to empty" stop being the same value — a distinction CSV
    # cannot carry at all.
    assert "permutations" not in tomllib.loads(text)["requirement"]["SR-001"]


def test_a_duplicate_id_is_a_PARSE_error_rather_than_a_check():
    text, expected = _convert()
    findings = mc.compare("f", "requirement", expected, text + text)
    assert findings and "twice" in findings[0]


@pytest.mark.parametrize(
    "corrupt,needle",
    [
        (lambda t: t.replace('title = "Addition"\n', ""), "title"),
        (lambda t: t.replace("add two numbers", "add three numbers"), "requirement"),
        (lambda t: t.replace('["SN-001", "SN-002"]', '["SN-001"]'), "sn_refs"),
        (lambda t: t.replace("phase = 3", "phase = 4"), "phase"),
    ],
    ids=["dropped-cell", "mangled-prose", "lost-ref", "changed-int"],
)
def test_the_loss_detector_actually_bites(corrupt, needle):
    text, expected = _convert()
    findings = mc.compare("f", "requirement", expected, corrupt(text))
    assert findings, "corruption of {} went unreported".format(needle)
    assert needle in findings[0]


def test_a_missing_row_is_reported():
    text, expected = _convert()
    expected["SR-999"] = {"title": "never emitted"}
    findings = mc.compare("f", "requirement", expected, text)
    assert any("SR-999" in f for f in findings)


def test_a_prose_cell_with_quotes_commas_and_a_pipe_survives():
    # The cells CSV fights: a literal `|` (which the SN markdown tables cannot
    # hold at all), embedded quotes, and commas.
    row = dict(ROW, Requirement='He said "a|b", then left.')
    text, expected = _convert([row])
    assert mc.compare("f", "requirement", expected, text) == []
    assert (
        tomllib.loads(text)["requirement"]["SR-001"]["requirement"]
        == 'He said "a|b", then left.'
    )


def test_the_meta_repos_own_registries_convert_losslessly():
    """The dogfood: the real spine, not a fixture. Reads only — `write=False`."""
    findings, written = mc.convert(ROOT, write=False)
    assert findings == [], findings[:5]
    assert written == []


# --- WI-443 / OI-14 part B: the last two registries onto the carrier ----------

# The row's shape since OI-67 (ruled (a), 2026-08-29): one owner, its consumers
# and a typed statement. `Provider`/`Signal`/`SignalNote`/`Req-Refs` left the
# vocabulary with that ruling, so a legacy CSV carrying them keys them as
# themselves — the degrade `test_a_retired_endpoint_column_converts_under_its_own_name`
# pins for the WI-455 pair.
IF_HEADER = [
    "IF-ID",
    "Owner",
    "Consumers",
    "Channel",
    "Data",
    "Rationale",
    "Version",
    "Status",
    "Component",
    "Notes",
]
IF_ROW = {
    "IF-ID": "IF-001",
    "Owner": "scripts/trace",
    "Consumers": "scripts/check;scripts/gen_okf",
    "Channel": "exit-code",
    "Data": '0 clean | 1 a finding; writes "report.md"',
    "Rationale": "",
    "Version": "v1",
    "Status": "Drafted",
    "Component": "",
    "Notes": "source - consumes nothing declared",
}
CMP_HEADER = [
    "CMP-ID",
    "Name",
    "Category",
    "Knowledge",
    "State",
    "SupersededBy",
    "PartOf",
    "Notes",
]
CMP_ROW = {
    "CMP-ID": "CMP-001",
    "Name": "W1 Registry & conformance",
    "Category": "software",
    "Knowledge": "registry-hygiene",
    "State": "planned",
    "SupersededBy": "",
    "PartOf": "",
    "Notes": "the spine and everything that decides whether it holds",
}


@pytest.mark.parametrize(
    "table,id_col,header,row",
    [
        ("interface", "IF-ID", IF_HEADER, IF_ROW),
        ("component", "CMP-ID", CMP_HEADER, CMP_ROW),
    ],
)
def test_the_two_new_tiers_round_trip_cell_for_cell(table, id_col, header, row):
    """The cutover's own oracle, on the two registries WI-443 moved.

    Both waited on OI-14 deliberately — converting a registry before the ruling
    that rewrites what its rows ARE converts it twice — so this is the ONE
    conversion each gets, and the round-trip is what proves no cell was spent
    on it. `SR-Refs` re-joins on `;`, the separator the registries actually use;
    an empty cell is an ABSENT KEY, never `""`."""
    text = mc.rows_to_toml(table, id_col, [row], header)
    expected = _expected([row], header=header, id_col=id_col)
    assert mc.compare("f", table, expected, text) == []
    parsed = tomllib.loads(text)[table][row[id_col]]
    # The empty cells did not become empty strings.
    for absent in ("rationale", "component", "superseded_by", "part_of"):
        assert absent not in parsed or parsed[absent], absent
    if table == "interface":
        # The owner is one endpoint in the consumers' own spelling (OI-67)...
        assert parsed["owner"] == "scripts/trace"
        # ...`Consumers` is a typed array (WI-455) — the cell always held
        # several `;`-joined endpoints on the rows that have several, and the
        # reader splits on `;` alone, so the array is what it already meant...
        assert parsed["consumers"] == ["scripts/check", "scripts/gen_okf"]
        # ...and the typed statement rides as two plain cells.
        assert parsed["channel"] == "exit-code"
        assert parsed["data"].startswith("0 clean")


def test_a_retired_endpoint_column_converts_under_its_own_name():
    """A legacy CSV still carrying `ThisProject`/`Counterpart` (retired at
    WI-455) keys them as THEMSELVES rather than guessing which side each was.

    The documented degrade, and the same one the retired `Status` column
    already had: the carrier converts, the schema tier then names the unknown
    key, and the adopter renames the cells deliberately (RESYNC_PACK.md).
    Guessing here would silently reverse every `Consumes` row, which is the one
    failure the migration entry is written to prevent."""
    header = ["IF-ID", "Direction", "ThisProject", "Counterpart", "Contract"]
    row = {
        "IF-ID": "IF-001",
        "Direction": "Consumes",
        "ThisProject": "scripts/check_perf",
        "Counterpart": "docs/requirements/performance-budgets.csv",
        "Contract": "reads the budgets registry",
    }
    parsed = tomllib.loads(mc.rows_to_toml("interface", "IF-ID", [row], header))
    cells = parsed["interface"]["IF-001"]
    assert cells["ThisProject"] == "scripts/check_perf"
    assert cells["Counterpart"] == "docs/requirements/performance-budgets.csv"
    # `Direction` still MAPS — the boundary tier keeps that column and its
    # in|out|inout reading; only the IF tier's reading of it retired.
    assert cells["direction"] == "Consumes"
    assert "provider" not in cells and "consumers" not in cells


def test_the_if_tier_has_exactly_ONE_declared_maturity_key():
    """The IF tier's maturity column, and the three names it has worn.

    HISTORY, because the name came BACK and that needs to be on the record.
    `Status` shipped on this tier UNDECLARED, meaning nothing; OI-14 part B
    retired it, and the absence was load-bearing — with no `KEY` entry a stray
    `Status` cell keyed as the literal `Status`, where the schema tier could see
    it, rather than being absorbed under a name a reader would trust. WI-442
    replaced `Stability` with `Approval` for the same defect one column later.
    The 2026-08-17 status unification then renamed `approval` -> `status`.

    So `status` is a DECLARED key on this tier again — and that is not the
    retired column returning. What made the old one dangerous was being
    undeclared: a cell no schema knew about, absorbed under a trusted name. This
    one IS the schema. What must stay true is the property both retirements were
    protecting: EXACTLY ONE maturity key on the row, never two that mean
    different things."""
    carrier = load_script("spine_carrier")
    keys = carrier.REGISTRY_KEYS["IF-ID"]
    assert "status" in keys
    assert "channel" in keys
    assert "rationale" in keys
    # The two retired spellings must not come back BESIDE it — two maturity keys
    # on one row is the defect, not the name.
    assert "stability" not in keys
    assert "approval" not in keys


def test_neither_new_registry_survives_under_its_old_carrier():
    """The house rule, asserted on the TREE rather than on a fixture: the
    conversion is only finished when the CSV is GONE. Both homes at once is a
    hard refusal (`spine_carrier.resolve`), so a lingering source file would
    fail every reader — this catches it in one place instead."""
    for stale in (
        "docs/requirements/interfaces.csv",
        "docs/requirements/components.csv",
        "project-trajectory/registries/interfaces.template.csv",
        "project-trajectory/registries/components.template.csv",
    ):
        assert not (ROOT / stale).exists(), stale
    for live in (
        "docs/requirements/interfaces.toml",
        "docs/requirements/components.toml",
        "project-trajectory/registries/interfaces.template.toml",
        "project-trajectory/registries/components.template.toml",
    ):
        assert (ROOT / live).is_file(), live


SN_MD = (
    "## Core needs\n\n"
    "| SN-ID | Need (plain language) | Why it matters | Priority | Acceptance |\n"
    "|---|---|---|---|---|\n"
    "| SN-001 | Add two numbers. | Demo. | M | add(1,2) is 3. |\n\n"
    "## Draft needs (unaccepted)\n\n"
    "| SN-ID | Need (plain language) | Why it matters | Priority | Acceptance |\n"
    "|---|---|---|---|---|\n"
    "| SN-002 | Subtract. | Demo. | S | tbd |\n\n"
    "## Edge cases\n\n"
    "| SN-ID | Lifecycle | Scenario | Expected behavior |\n"
    "|---|---|---|---|\n"
    "| SN-003 | Provision | Missing dependency | named refusal |\n"
)


def test_sn_edge_rows_keep_their_native_fields(tmp_path):
    """The edge-case table has its own columns, and the carrier keeps them.

    `traj_parse._sn_fields` folds an edge row onto the core four for the
    generated exports (its Scenario reads as the need). That fold is a
    PRESENTATION rule the markdown table forced; baking it into the carrier
    would make the export's reading the only reading there is.

    Driven over a FIXTURE rather than the live registry (which is TOML since the
    cutover, so it has no markdown source left to convert), and then re-asserted
    against the live carrier below — the fixture proves the conversion rule, the
    live half proves the repo actually carries it.
    """
    src = tmp_path / "stakeholder-needs.md"
    src.write_text(SN_MD, encoding="utf-8")
    needs = mc.read_sn(src)
    kinds = {kind for _, kind, _ in needs}
    assert kinds == {"core", "draft", "edge"}
    edge = next(f for _, kind, f in needs if kind == "edge")
    assert set(edge) == {"lifecycle", "scenario", "expected"}
    parsed = tomllib.loads(mc.sn_to_toml(needs))["need"]
    # `kind` does NOT survive the conversion — it conflated maturity with row
    # TYPE, and both halves resolved: maturity became the spine's one `status`
    # word, the `edge` type retired (2026-08-17j). What must survive is the
    # edge row's CELLS: a converter that dropped them would lose the content
    # while the loss oracle stayed quiet about a field it no longer expects.
    assert all("status" in row for row in parsed.values())
    assert not any("kind" in row for row in parsed.values())
    assert set(parsed["SN-003"]) == {"status", "lifecycle", "scenario", "expected"}
    assert {rid: row["status"] for rid, row in parsed.items()} == {
        "SN-001": "Accepted",
        "SN-002": "Drafted",
        "SN-003": "Accepted",
    }


def test_the_live_need_carrier_holds_no_orphaned_edge_fields():
    """The edge TIER retired from the live registry (OI-18, ruled 2026-08-13).

    The ten edge rows dissolved into the requirements that already carried
    them, so the live registry now holds ZERO `kind = "edge"` rows — and no
    surviving row may carry the edge-only fields (`lifecycle`/`scenario`/
    `expected`), which would be a half-dissolved state no reader defines.
    The converter's edge-field RULE stays proven by the fixture test above,
    and the SHIPPED TEMPLATE still carries edge examples until the schema
    batch sheds those fields (the OI-18 blast-radius sequencing).
    """
    live = ROOT / "docs" / "requirements" / "stakeholder-needs.toml"
    needs = tomllib.loads(live.read_text(encoding="utf-8"))["need"]
    edges = [nid for nid, n in needs.items() if "kind" in n]
    assert not edges, (
        "OI-18 dissolved the edge tier and the status unification deleted the "
        "field that declared it; a row carrying `kind` at all is a regression "
        "against both rulings: " + str(edges)
    )
    strays = {
        nid: sorted({"lifecycle", "scenario", "expected"} & set(n))
        for nid, n in needs.items()
        if {"lifecycle", "scenario", "expected"} & set(n)
    }
    assert not strays, "edge-only fields on non-edge rows: " + str(strays)


# --- the loss oracle must not be the thing under test ------------------------


def _spine_repo(tmp_path, **files):
    (tmp_path / "docs" / "requirements").mkdir(parents=True, exist_ok=True)
    (tmp_path / "docs" / "test").mkdir(parents=True, exist_ok=True)
    for rel, text in files.items():
        (tmp_path / rel).write_text(text, encoding="utf-8")
    return tmp_path


def test_a_need_under_an_UNRECOGNISED_heading_is_not_silently_dropped(tmp_path):
    """The review's BLOCKER 2(a).

    `read_sn` classified a table by its heading and skipped every row under a
    heading it did not name — and the loss oracle was built FROM `read_sn`'s
    output, so a whole table vanished with `findings == []`. A converter cannot
    certify its own blind spot. An unfamiliar heading is a naming choice, not a
    statement that the rows below are not needs.
    """
    root = _spine_repo(
        tmp_path,
        **{
            "docs/requirements/stakeholder-needs.md": (
                "## Miscellaneous\n\n"
                "| SN-ID | Need | Why | Priority | Acceptance |\n"
                "|---|---|---|---|---|\n"
                "| SN-123 | a real need | matters | M | works |\n"
            )
        },
    )
    findings, _ = mc.convert(root, write=False)
    assert findings == [], findings
    ids = [
        rid
        for rid, _kind, _f in mc.read_sn(
            root / "docs/requirements/stakeholder-needs.md"
        )
    ]
    assert ids == ["SN-123"]


def test_the_raw_oracle_bites_when_the_READER_goes_blind(monkeypatch, tmp_path):
    """...and the second leg, which is what makes the fix durable.

    Fixing `read_sn` closes today's hole; it does nothing for tomorrow's. The
    raw-source oracle reads need ids off the markdown with no reference to how
    the reader interpreted it, so ANY future reader regression surfaces as a
    finding instead of as a silent omission. Driven by blinding the reader.
    """
    root = _spine_repo(
        tmp_path,
        **{
            "docs/requirements/stakeholder-needs.md": (
                "## Core needs\n\n"
                "| SN-ID | Need | Why | Priority | Acceptance |\n"
                "|---|---|---|---|---|\n"
                "| SN-001 | a real need | matters | M | works |\n"
            )
        },
    )
    assert mc.convert(root, write=False)[0] == []
    monkeypatch.setattr(mc, "read_sn", lambda path: [])
    findings, _ = mc.convert(root, write=False)
    assert findings and "SN-001" in findings[0]
    assert "absent from the conversion" in findings[0]


def test_cell_whitespace_is_CONTENT_and_survives_the_conversion(tmp_path):
    """The review's BLOCKER 2(b).

    The converter stripped each cell and the oracle stripped its expectation,
    so a cell whose leading/trailing whitespace was content lost it and the
    round-trip check reported `findings == []` — comparing the converter's
    output against the converter's own reading of the source.
    """
    padded = "  leading and trailing prose  "
    root = _spine_repo(
        tmp_path,
        **{
            "docs/requirements/system-requirements.csv": (
                'SR-ID,Title,Requirement,Status\nSR-001,T,"{}",Accepted\n'.format(
                    padded
                )
            )
        },
    )
    findings, _ = mc.convert(root, write=True)
    assert findings == [], findings
    out = tomllib.loads(
        (root / "docs/requirements/system-requirements.toml").read_text(
            encoding="utf-8"
        )
    )
    assert out["requirement"]["SR-001"]["requirement"] == padded

    # A whitespace-ONLY cell is still an empty cell — an absent key, not a
    # cell holding spaces. That is the one place the strip survives.
    root2 = _spine_repo(
        tmp_path / "b",
        **{
            "docs/requirements/system-requirements.csv": (
                'SR-ID,Title,Requirement,Status\nSR-001,T,"   ",Accepted\n'
            )
        },
    )
    findings2, _ = mc.convert(root2, write=True)
    assert findings2 == [], findings2
    out2 = tomllib.loads(
        (root2 / "docs/requirements/system-requirements.toml").read_text(
            encoding="utf-8"
        )
    )
    assert "requirement" not in out2["requirement"]["SR-001"]


def test_the_pack_recipe_run_verbatim_leaves_the_registries_TRACKED(tmp_path):
    """The review's BLOCKER 1, driven as the adopter would run it.

    The recipe wrote four TOML files and then staged four DELETIONS with
    `git rm`, never staging the new files — so an adopter following it verbatim
    committed the removal of their whole spine. This lifts the fenced commands
    OUT of the doc and runs them, so the doc and the behaviour cannot drift:
    a recipe nobody executes is prose. (The recipe moved from ADOPTING.md §6 to
    RESYNC_PACK.md at OI-27's one-home ruling; the extraction follows it.)
    """
    import re

    adopting = (ROOT / "project-trajectory" / "RESYNC_PACK.md").read_text(
        encoding="utf-8"
    )
    block = adopting.split("**Run it, check it, then stage BOTH sides")[1]
    recipe = block.split("```")[1]
    # The commands, with the doc's line continuations joined and comments cut.
    commands = [
        line.strip()
        for line in re.sub(r"\\\n\s+", " ", recipe).split("\n")
        if line.strip() and not line.strip().startswith("#")
    ]
    assert any(c.startswith("git add") for c in commands), commands
    assert any(c.startswith("git rm") for c in commands), commands

    root = _spine_repo(
        tmp_path,
        **{
            "docs/requirements/stakeholder-needs.md": (
                "## Core needs\n\n"
                "| SN-ID | Need | Why | Priority | Acceptance |\n"
                "|---|---|---|---|---|\n"
                "| SN-001 | a need | matters | M | works |\n"
            ),
            "docs/requirements/system-requirements.csv": (
                "SR-ID,Title,SN-Refs,Status\nSR-001,Adder,SN-001,Accepted\n"
            ),
            "docs/requirements/low-level-requirements.csv": (
                "LLR-ID,SR-Refs,Title,Status\nLLR-001,SR-001,Core,Accepted\n"
            ),
            "docs/test/test-cases.csv": (
                "TC-ID,Verifies,Method,Status\nTC-001,SR-001;LLR-001,run,Accepted\n"
            ),
        },
    )

    def run(*argv):
        return subprocess.run(argv, cwd=root, check=True, capture_output=True)

    run("git", "init", "-q")
    pin_autocrlf(root)  # WI-461/WI-465; see conftest.pin_autocrlf
    run("git", "add", "-A")
    run("git", "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "before")

    for command in commands:
        argv = command.split("#")[0].split()
        if argv[0] == "python":
            # The adopter's `scripts/migrate_carrier.py` is this kit's shipped
            # copy; everything else about the invocation is theirs, including
            # `--root .` resolving against their repo, so it runs as a
            # SUBPROCESS from `root` rather than in-process from the test's cwd.
            proc = subprocess.run(
                [sys.executable, str(SCRIPTS / "migrate_carrier.py")] + argv[2:],
                cwd=root,
                capture_output=True,
                text=True,
            )
            assert proc.returncode == 0, command + "\n" + proc.stdout + proc.stderr
        elif argv[:2] == ["git", "status"]:
            continue
        else:
            run(*argv)
    run("git", "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "cutover")

    tracked = subprocess.run(
        ["git", "ls-files"], cwd=root, capture_output=True, text=True
    ).stdout.split()
    for rel in (
        "docs/requirements/stakeholder-needs.toml",
        "docs/requirements/system-requirements.toml",
        "docs/requirements/low-level-requirements.toml",
        "docs/test/test-cases.toml",
    ):
        assert rel in tracked, (rel, tracked)
    for rel in (
        "docs/requirements/stakeholder-needs.md",
        "docs/requirements/system-requirements.csv",
    ):
        assert rel not in tracked, rel
    # ...and the committed content is the CONVERSION, not an empty shell.
    committed = subprocess.run(
        ["git", "show", "HEAD:docs/requirements/system-requirements.toml"],
        cwd=root,
        capture_output=True,
        text=True,
    ).stdout
    assert tomllib.loads(committed)["requirement"]["SR-001"]["title"] == "Adder"


# --- batch-2: the off-spine registries (repo-lock §8.1) ------------------------
# open-items and agents joined the carrier on the SAME converter, which is the
# ruling's point: a second converter drifts from the first, and the divergence
# is silent content loss. What is genuinely new on this branch is a COMMENT
# (agents.csv carries a `# tag-rank:` line agent_route PARSES) and a DOTTED ID
# (`ANTHROPIC-OPUS-4.8`, which TOML reads as a table path unless quoted), so
# both get their own planted corruption.

AGENTS_CSV = (
    "Id,Family,Model,Version,Tier,CmdTemplate,Env,Notes\n"
    "# a prose line, with commas, that DictReader would read as a nine-cell row\n"
    "# tag-rank: ga>preview>beta>exp\n"
    'ANTHROPIC-OPUS-4.8,ANTHROPIC,opus,4.8,strong,"c -p {model}",K=v,note\n'
    "# a comment BETWEEN rows, which must stay between them\n"
    "OPENAI-GPT-5.2,OPENAI,gpt,5.2,quick,codex {model},,\n"
)


def _convert_agents(tmp_path, text=AGENTS_CSV):
    src = tmp_path / "docs" / "agents.csv"
    src.parent.mkdir(parents=True, exist_ok=True)
    src.write_text(text, encoding="utf-8", newline="")
    findings, written = mc.convert(tmp_path, write=True)
    return findings, (tmp_path / "docs" / "agents.toml").read_text(encoding="utf-8")


def test_a_dotted_id_is_quoted_so_toml_does_not_read_it_as_a_table_path(tmp_path):
    findings, out = _convert_agents(tmp_path)
    assert findings == [], findings
    assert '[agent."ANTHROPIC-OPUS-4.8"]' in out
    # ...and the id comes back WHOLE, which is the property that matters.
    parsed = tomllib.loads(out)["agent"]
    assert set(parsed) == {"ANTHROPIC-OPUS-4.8", "OPENAI-GPT-5.2"}
    assert parsed["ANTHROPIC-OPUS-4.8"]["version"] == "4.8"


def test_the_dotted_id_leg_catches_a_bare_key(tmp_path):
    """PLANTED CORRUPTION on the oracle that exists for this defect.

    Written bare, `[agent.ANTHROPIC-OPUS-4.8]` is VALID TOML — it declares two
    nested tables — so the emitted file parses, and a checker built from the
    converter's own key construction finds the row exactly where it put it. Only
    reading the ids off the RAW source catches it, which is what `raw_id_findings`
    does; this proves it can fail."""
    _findings, out = _convert_agents(tmp_path)
    corrupt = out.replace('[agent."ANTHROPIC-OPUS-4.8"]', "[agent.ANTHROPIC-OPUS-4.8]")
    assert corrupt != out
    tomllib.loads(corrupt)  # still parses — that is the whole hazard
    findings = mc.raw_id_findings("agents.csv", "agent", AGENTS_CSV, corrupt)
    assert findings and "ANTHROPIC-OPUS-4.8" in findings[0]


def test_comments_survive_byte_for_byte_and_in_place(tmp_path):
    _findings, out = _convert_agents(tmp_path)
    lines = out.split("\n")
    for raw in (
        "# a prose line, with commas, that DictReader would read as a nine-cell row",
        "# tag-rank: ga>preview>beta>exp",
        "# a comment BETWEEN rows, which must stay between them",
    ):
        assert raw in lines, raw
    # IN PLACE: the between-rows comment stays between them, so prose that
    # documents a row keeps pointing at the row it documents.
    assert lines.index(
        "# a comment BETWEEN rows, which must stay between them"
    ) > lines.index('[agent."ANTHROPIC-OPUS-4.8"]')
    assert lines.index("# a comment BETWEEN rows, which must stay between them") < (
        lines.index('[agent."OPENAI-GPT-5.2"]')
    )


def test_the_comment_leg_catches_a_dropped_comment(tmp_path):
    """The `# tag-rank:` line is EXECUTABLE — `agent_route.load_tag_rank` parses
    it — so a converter that silently dropped comments would reset the maturity
    vocabulary that resolves a version-less enable-list token. Planted."""
    _findings, out = _convert_agents(tmp_path)
    _h, _r, comments, _f = mc.read_csv_records(AGENTS_CSV, "Id")
    assert mc.raw_comment_findings("agents.csv", comments, out) == []
    corrupt = out.replace("# tag-rank: ga>preview>beta>exp\n", "")
    findings = mc.raw_comment_findings("agents.csv", comments, corrupt)
    assert findings and "tag-rank" in findings[0]


def test_a_comment_is_never_read_as_a_row(tmp_path):
    """`csv.DictReader` splits the prose line on its commas and hands back a row
    whose `Id` is the first clause — which is how a comment becomes a model the
    router might try to launch. The record split refuses that."""
    _h, rows, comments, _f = mc.read_csv_records(AGENTS_CSV, "Id")
    assert [r["Id"] for r in rows] == ["ANTHROPIC-OPUS-4.8", "OPENAI-GPT-5.2"]
    assert len(comments) == 3


def test_a_long_open_items_cell_round_trips_cell_for_cell(tmp_path):
    """The loudest case in the repo: open-items holds a 3,126-character cell.
    A multi-line TOML string is what makes it representable at all."""
    long_cell = "· ".join(
        "option {} with its FOR and AGAINST".format(i) for i in range(90)
    )
    assert len(long_cell) > 3000
    src = tmp_path / "docs" / "requirements" / "open-items.csv"
    src.parent.mkdir(parents=True, exist_ok=True)
    src.write_text(
        'OI-ID,Title,Status,Options,WI-Refs\nOI-1,t,pending,"{}","WI-1;WI-2"\n'.format(
            long_cell
        ),
        encoding="utf-8",
        newline="",
    )
    findings, _written = mc.convert(tmp_path, write=True)
    assert findings == [], findings
    out = (tmp_path / "docs" / "requirements" / "open-items.toml").read_text(
        encoding="utf-8"
    )
    row = tomllib.loads(out)["open_item"]["OI-1"]
    assert row["options"] == long_cell  # byte-exact, not merely "close"
    assert 'options = """' in out, "a long value is a multi-line basic string"
    assert row["wi_refs"] == ["WI-1", "WI-2"]  # a ref list is a typed array


def test_an_embedded_newline_survives_the_off_spine_branch(tmp_path):
    """CSV *can* hold a newline inside a quoted cell, and the record splitter
    recovers raw lines through `csv.reader.line_num` precisely so a `#` inside
    one is not mistaken for a comment (which would cut the row in half)."""
    src = tmp_path / "docs" / "requirements" / "open-items.csv"
    src.parent.mkdir(parents=True, exist_ok=True)
    src.write_text(
        "OI-ID,Title,Status,Decision\n"
        'OI-1,t,pending,"first line\n# not a comment\nthird line"\n',
        encoding="utf-8",
        newline="",
    )
    findings, _written = mc.convert(tmp_path, write=True)
    assert findings == [], findings
    out = (tmp_path / "docs" / "requirements" / "open-items.toml").read_text(
        encoding="utf-8"
    )
    assert (
        tomllib.loads(out)["open_item"]["OI-1"]["decision"]
        == "first line\n# not a comment\nthird line"
    )


def test_a_cell_past_the_header_is_a_finding_not_a_silent_truncation(tmp_path):
    """`zip(header, record)` drops a trailing cell without a word. The shape
    check exists because a stray comma inside an unquoted cell is content, and
    content is not this conversion's to lose."""
    _h, _r, _c, findings = mc.read_csv_records(
        "OI-ID,Title\nOI-1,t,an extra cell nobody declared\n", "OI-ID"
    )
    assert findings and "past the" in findings[0]


def test_the_meta_repos_own_off_spine_registries_are_already_converted():
    """Post-cutover this is the IDEMPOTENCE proof: the `.csv` sources are gone,
    so `convert` skips them and reports nothing — the same shape that lets an
    adopter run the tool twice."""
    findings, written = mc.convert(ROOT, write=False)
    assert findings == [], findings[:5]
    for rel in ("docs/requirements/open-items.csv", "docs/agents.csv"):
        assert not (ROOT / rel).exists(), rel


# --- OI-67: the IF row's SHAPE change, converted in place ---------------------

OLD_SHAPE_IFS = """# a header comment that must survive
[interface.IF-001]
provider = "scripts/trace"
consumers = ["scripts/check"]
contract = \"\"\"trace.py CLI: --strict exits 1 on an orphan.\"\"\"
signal = "discrete"
signal_note = \"\"\"the exit code is the
bounded part\"\"\"
req_refs = ["SR-001", "SR-002"]
owner = "SR-001"
version = "v1"
status = "Drafted"

[interface.IF-002]
consumers = ["scripts/check"]
contract = "reads the budgets registry"
signal = "variable"
req_refs = ["SR-003"]
owner = "LLR-001"
version = "v1"
status = "Drafted"
notes = "kept verbatim"

[interface.IF-003]
consumers = ["scripts/check_perf"]
contract = "a published medium no cell ever named"
signal = "variable"
req_refs = ["SR-004"]
owner = "SR-004"
version = "v1"
status = "Drafted"
"""

OLD_SHAPE_LLRS = """[design.LLR-001]
sr_refs = ["SR-003"]
title = "the budgets reader"
module = "project-trajectory/scripts/check_perf.py"
status = "Drafted"
"""


def _if_shape_repo(tmp_path, ifs=OLD_SHAPE_IFS):
    req = tmp_path / "docs" / "requirements"
    req.mkdir(parents=True)
    (req / "interfaces.toml").write_text(ifs, encoding="utf-8")
    (req / "low-level-requirements.toml").write_text(OLD_SHAPE_LLRS, encoding="utf-8")
    return tmp_path


def test_the_if_shape_converter_folds_the_owner_and_drops_the_four_retired_cells(
    tmp_path,
):
    """Implements: TC-629"""
    root = _if_shape_repo(tmp_path)
    report, written = mc.convert_if_shape(root, write=True)
    assert [p.name for p in written] == ["interfaces.toml"]
    text = (root / "docs/requirements/interfaces.toml").read_text(encoding="utf-8")
    rows = tomllib.loads(text)["interface"]
    # The stated provider wins; the LLR owner folds to its single module (in the
    # short spelling the far side already uses); nothing retired survives.
    assert rows["IF-001"]["owner"] == "scripts/trace"
    assert rows["IF-002"]["owner"] == "scripts/check_perf"
    for rid in ("IF-001", "IF-002", "IF-003"):
        assert not set(rows[rid]) & set(mc.IF_RETIRED), rid
        assert rows[rid]["channel"] in ("call", "file", "bytes"), rid
        assert rows[rid]["consumers"], rid  # the far side is KEPT as consumers
    # The legacy cell and every other cell survive verbatim.
    assert rows["IF-001"]["contract"].startswith("trace.py CLI")
    assert rows["IF-002"]["notes"] == "kept verbatim"
    assert text.startswith("# a header comment that must survive\n")
    # The one owner nobody can derive is left AS IS and reported, never guessed.
    assert rows["IF-003"]["owner"] == "SR-004"
    assert any("IF-003: owner 'SR-004' could not be derived" in r for r in report)
    # Nothing leaves unseen: the dropped req_refs are printed beside their row.
    assert any("IF-001: req_refs ['SR-001', 'SR-002'] dropped" in r for r in report)
    assert any("IF-002: channel seeded 'call'" in r for r in report)
    assert report[0].startswith("docs/requirements/interfaces.toml: 3 row(s) rewritten")


SEEDED_CHANNEL_IFS = """# rows whose owners seed each channel kind
[interface.IF-000]
owner = "CMP-000"
provider = "scripts/example.py"
consumers = ["CMP-000"]

[interface.IF-010]
owner = "CMP-001"
provider = "external:upstream docs"
consumers = ["CMP-002"]

[interface.IF-011]
owner = "CMP-001"
provider = "docs/requirements/"
consumers = ["CMP-002"]

[interface.IF-012]
owner = "CMP-001"
provider = "docs/stack.ini"
consumers = ["CMP-002"]

[interface.IF-013]
owner = "CMP-001"
provider = "scripts/trace"
consumers = ["CMP-002"]
"""


def test_the_if_shape_converter_seeds_each_channel_from_the_owner_and_skips_the_example(
    tmp_path,
):
    """An external party's row seeds bytes, a directory's and a file's seed
    file, any other owner seeds call; the example row is left as written.

    Implements: TC-629"""
    root = _if_shape_repo(tmp_path, ifs=SEEDED_CHANNEL_IFS)
    report, _written = mc.convert_if_shape(root, write=True)
    text = (root / "docs/requirements/interfaces.toml").read_text(encoding="utf-8")
    rows = tomllib.loads(text)["interface"]
    assert {
        rid: rows[rid]["channel"] for rid in ("IF-010", "IF-011", "IF-012", "IF-013")
    } == {
        "IF-010": "bytes",
        "IF-011": "file",
        "IF-012": "file",
        "IF-013": "call",
    }
    assert rows["IF-010"]["owner"] == "external:upstream docs"
    assert any("IF-012: channel seeded 'file'" in r for r in report)
    # The example row keeps its earlier shape untouched and is not counted.
    assert rows["IF-000"] == {
        "owner": "CMP-000",
        "provider": "scripts/example.py",
        "consumers": ["CMP-000"],
    }
    assert report[0].endswith(
        "4 row(s) rewritten to the owner / far side / channel shape"
    )


MIXED_KIND_IFS = """# rows of all three kinds, beside an example row
[interface.IF-000]
owner = "CMP-000"
provider = "scripts/example.py"
consumers = ["CMP-000"]
channel = "call"
signal = "discrete"

[interface.IF-020]
owner = "CMP-001"
provider = "scripts/a"
consumers = ["CMP-002"]
data = "rows"

[interface.IF-021]
owner = "CMP-001"
provider = "scripts/b.py"
consumers = ["CMP-002"]
channel = "call"
signal = "discrete"
data = "rows"

[interface.IF-022]
owner = "LLR-001"
consumers = ["CMP-002"]
channel = "stdout"
req_refs = ["SR-003"]
signal_note = \"\"\"the exit code is the
bounded part\"\"\"

[interface.IF-023]
owner = "SR-004"
consumers = ["CMP-002"]
channel = "env"
signal = "variable"

[interface.IF-024]
owner = "scripts/c"
consumers = ["CMP-002"]
channel = "file"
data = "rows"
"""

MIXED_KIND_IFS_MIGRATED = """# rows of all three kinds, beside an example row
[interface.IF-000]
owner = "CMP-000"
provider = "scripts/example.py"
consumers = ["CMP-000"]
channel = "call"
signal = "discrete"

[interface.IF-020]
owner = "scripts/a"
consumers = ["CMP-002"]
channel = "call"
data = "rows"

[interface.IF-021]
owner = "scripts/b.py"
consumers = ["CMP-002"]
channel = "call"
data = "rows"

[interface.IF-022]
owner = "scripts/check_perf"
consumers = ["CMP-002"]
channel = "stdout"

[interface.IF-023]
owner = "SR-004"
consumers = ["CMP-002"]
channel = "env"

[interface.IF-024]
owner = "scripts/c"
consumers = ["CMP-002"]
channel = "file"
data = "rows"
"""


def test_the_if_shape_converter_keeps_a_rows_own_channel_and_migrates_a_registry_mixing_the_three_kinds(
    tmp_path,
):
    """A row carrying a channel beside retired cells keeps its own channel and
    gains no seeded one: its retired cells go, its owner is derived as for a
    row with no channel (the provider, the design row's one module, or left
    as written and named), and the report names the channel it kept. Each
    kept channel is one no seed would give the row, so a doubled or a
    replaced channel cannot pass. Beside it, a row with no channel is
    rewritten as before, and the current-shape row and the example row are
    left as written.

    Implements: TC-629"""
    root = _if_shape_repo(tmp_path, ifs=MIXED_KIND_IFS)
    report, written = mc.convert_if_shape(root, write=True)
    assert [p.name for p in written] == ["interfaces.toml"]
    text = (root / "docs/requirements/interfaces.toml").read_text(encoding="utf-8")
    assert text == MIXED_KIND_IFS_MIGRATED
    rows = tomllib.loads(text)["interface"]
    assert {rid: row["channel"] for rid, row in rows.items()} == {
        "IF-000": "call",
        "IF-020": "call",
        "IF-021": "call",
        "IF-022": "stdout",
        "IF-023": "env",
        "IF-024": "file",
    }
    far = "move `consumers` to `requestors` where the far side puts information INTO the owner"
    assert report == [
        "docs/requirements/interfaces.toml: 4 row(s) rewritten to the owner / "
        "far side / channel shape",
        "IF-020: channel seeded 'call' from the owner's kind — confirm it, and " + far,
        "IF-021: channel 'call' kept from the row, none seeded — " + far,
        "IF-022: req_refs ['SR-003'] dropped — the requirement is reached through "
        "the owner, never stated on the row",
        "IF-022: channel 'stdout' kept from the row, none seeded — " + far,
        "IF-023: owner 'SR-004' could not be derived (no provider, no "
        "single-module design row) — name the medium this seam plugs into by hand",
        "IF-023: channel 'env' kept from the row, none seeded — " + far,
    ]
    # Converted once, every row is in the current shape: a second run rewrites
    # nothing.
    report2, written2 = mc.convert_if_shape(root, write=True)
    assert written2 == []
    assert report2 == [
        "docs/requirements/interfaces.toml: 0 row(s) rewritten to the owner / "
        "far side / channel shape"
    ]


def test_the_if_shape_converter_is_a_no_op_on_the_new_shape_and_check_writes_nothing(
    tmp_path,
):
    """Implements: TC-629"""
    root = _if_shape_repo(tmp_path)
    before = (root / "docs/requirements/interfaces.toml").read_bytes()
    report, written = mc.convert_if_shape(root, write=False)
    assert written == []
    assert (root / "docs/requirements/interfaces.toml").read_bytes() == before
    assert report[0].endswith(
        "3 row(s) rewritten to the owner / far side / channel shape"
    )
    # Converted once, the registry is the new shape and a second pass rewrites nothing.
    mc.convert_if_shape(root, write=True)
    after = (root / "docs/requirements/interfaces.toml").read_bytes()
    report2, written2 = mc.convert_if_shape(root, write=True)
    assert written2 == []
    assert report2[0] == (
        "docs/requirements/interfaces.toml: 0 row(s) rewritten to the owner / "
        "far side / channel shape"
    )
    # The armed gate's migration list: a `contract` cell is never dropped (its
    # content has no mechanical home), so every pass names each row still
    # carrying one, and nothing else.
    assert [r.split(":")[0] for r in report2[1:]] == ["IF-001", "IF-002", "IF-003"]
    assert all("still carries a `contract` cell" in r for r in report2[1:])
    assert (root / "docs/requirements/interfaces.toml").read_bytes() == after


def test_the_meta_repos_own_registry_is_already_the_new_shape():
    # The dogfood: the kit's registry converted at WI-528, and the converter
    # agrees — reads only.
    report, written = mc.convert_if_shape(ROOT, write=False)
    assert written == [] and report[0].endswith(
        "0 row(s) rewritten to the owner / far side / channel shape"
    )


def test_the_if_shape_cli_reports_and_honours_check(tmp_path):
    """Implements: TC-629"""
    import subprocess
    import sys

    root = _if_shape_repo(tmp_path)
    script = ROOT / "project-trajectory" / "scripts" / "migrate_carrier.py"
    proc = subprocess.run(
        [sys.executable, str(script), "--root", str(root), "--if-shape", "--check"],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "3 row(s) rewritten" in proc.stdout and "nothing written" in proc.stdout
    assert "owner 'SR-004' could not be derived" in proc.stdout
    assert 'provider = "scripts/trace"' in (
        root / "docs/requirements/interfaces.toml"
    ).read_text(encoding="utf-8")


def test_the_command_names_each_lost_cell_exits_1_and_its_check_mode_writes_nothing(
    tmp_path, monkeypatch, capsys
):
    """The converting arm as a command. Its check mode converts and compares in
    memory and writes nothing; a writing run prints one line per registry it
    converts and copies a status word it does not recognise rather than mapping
    it; a cell that does not survive the round trip prints a LOSSY line naming
    the registry, the row and the cell on the error stream, the run says it
    refused, counting the lost cells, and exits 1, writing nothing."""
    req = tmp_path / "docs" / "requirements"
    req.mkdir(parents=True)
    (req / "system-requirements.csv").write_text(
        "SR-ID,Title,Status\nSR-001,Adder,Modified\n", encoding="utf-8"
    )
    dest = req / "system-requirements.toml"

    assert mc.main(["--root", str(tmp_path), "--check"]) == 0
    assert "migrate_carrier: round-trip clean." in capsys.readouterr().out
    assert not dest.exists(), "the check mode wrote the converted registry"

    assert mc.main(["--root", str(tmp_path)]) == 0
    out = capsys.readouterr().out
    assert (
        "migrate_carrier: docs/requirements/system-requirements.csv -> "
        "docs/requirements/system-requirements.toml (1 rows, "
    ) in out
    row = tomllib.loads(dest.read_text(encoding="utf-8"))["requirement"]["SR-001"]
    assert row["status"] == "Modified", "a status word is copied, never mapped"

    dest.unlink()
    real = mc.rows_to_toml
    monkeypatch.setattr(
        mc,
        "rows_to_toml",
        lambda *a, **k: real(*a, **k).replace('title = "Adder"\n', ""),
    )
    assert mc.main(["--root", str(tmp_path)]) == 1
    err = capsys.readouterr().err
    lossy = [
        ln for ln in err.splitlines() if ln.startswith("migrate_carrier: LOSSY - ")
    ]
    assert len(lossy) == 1, err
    assert "system-requirements.csv SR-001.title" in lossy[0], lossy
    assert "migrate_carrier: REFUSED - 1 cell(s) did not survive the round-trip" in err
    assert not dest.exists(), "a writing run that finds a loss wrote its file"


# A registry that loses a cell beside one that converts clean, on the spine and
# off it in turn. Each loss is a duplicated id: the conversion emits the table
# twice, and the comparison finds the emitted text does not parse.
LOSSY_TREES = {
    "a spine registry losing a cell beside a clean off-spine one": {
        "docs/requirements/system-requirements.csv": (
            "SR-ID,Title,Status\nSR-001,Adder,Accepted\nSR-001,Adder again,Accepted\n"
        ),
        "docs/requirements/open-items.csv": "OI-ID,Title,Status\nOI-1,t,pending\n",
    },
    "a clean spine registry beside an off-spine one losing a cell": {
        "docs/requirements/system-requirements.csv": (
            "SR-ID,Title,Status\nSR-001,Adder,Accepted\n"
        ),
        "docs/requirements/open-items.csv": (
            "OI-ID,Title,Status\nOI-1,t,pending\nOI-1,t again,pending\n"
        ),
    },
}


def test_a_writing_run_that_finds_a_loss_writes_no_registry_it_converts(
    tmp_path, capsys
):
    """A writing run converts and compares every registry, on the spine and
    off it, before it writes any, and writes none when one loses a cell: the
    clean registry beside the lossy one is left unconverted too, so a refused
    run never leaves some registries converted and others not. What it prints
    and its exit code are the check mode's."""
    for index, (case, files) in enumerate(LOSSY_TREES.items()):
        root = tmp_path / str(index)
        for rel, text in files.items():
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_text(text, encoding="utf-8", newline="")
        sources = {rel: (root / rel).read_bytes() for rel in files}

        assert mc.main(["--root", str(root), "--check"]) == 1, case
        checked = capsys.readouterr()
        assert mc.main(["--root", str(root)]) == 1, case
        wrote = capsys.readouterr()

        assert "emitted TOML does not parse" in wrote.err, case
        assert (wrote.out, wrote.err) == (checked.out, checked.err), case
        assert sorted(p.name for p in root.rglob("*.toml")) == [], case
        assert {rel: (root / rel).read_bytes() for rel in files} == sources, case


CLEAN_TREE = {
    "docs/requirements/stakeholder-needs.md": (
        "## Core needs\n\n"
        "| SN-ID | Need | Why | Priority | Acceptance |\n"
        "|---|---|---|---|---|\n"
        "| SN-001 | a need | matters | M | works |\n"
    ),
    "docs/requirements/system-requirements.csv": (
        "SR-ID,Title,SN-Refs,Phase,Status\nSR-001,Adder,SN-001,3,Accepted\n"
    ),
    "docs/requirements/low-level-requirements.csv": (
        "LLR-ID,SR-Refs,Title,Phase,Status\nLLR-001,SR-001,Core,later,Accepted\n"
    ),
    "docs/test/test-cases.csv": (
        "TC-ID,Verifies,Method,Status\nTC-001,SR-001;LLR-001,run,Accepted\n"
    ),
    "docs/requirements/open-items.csv": (
        "OI-ID,Title,Status,WI-Refs\nOI-1,t,pending,WI-1;WI-2\n"
    ),
    "docs/agents.csv": (
        "Id,Family,Model,Version,Tier,CmdTemplate,Env,Notes\n"
        "# tag-rank: ga>preview>beta>exp\n"
        "ANTHROPIC-OPUS-4.8,ANTHROPIC,opus,4.8,strong,c -p {model},,note\n"
    ),
}

# Each converted registry, in the order the conversion writes them: the needs,
# the spine CSVs in path order, then the off-spine CSVs in path order.
CLEAN_TREE_CONVERTED = {
    "docs/requirements/stakeholder-needs.toml": (
        '[need.SN-001]\nstatus = "Accepted"\nneed = "a need"\nwhy = "matters"\n'
        'priority = "M"\nacceptance = "works"\n\n'
    ),
    "docs/requirements/low-level-requirements.toml": (
        '[design.LLR-001]\nsr_refs = ["SR-001"]\ntitle = "Core"\nphase = "later"\n'
        'status = "Accepted"\n\n'
    ),
    "docs/requirements/system-requirements.toml": (
        '[requirement.SR-001]\ntitle = "Adder"\nsn_refs = ["SN-001"]\nphase = 3\n'
        'status = "Accepted"\n\n'
    ),
    "docs/test/test-cases.toml": (
        '[test.TC-001]\nverifies = ["SR-001", "LLR-001"]\nmethod = "run"\n'
        'status = "Accepted"\n\n'
    ),
    "docs/agents.toml": (
        "# tag-rank: ga>preview>beta>exp\n\n"
        '[agent."ANTHROPIC-OPUS-4.8"]\nfamily = "ANTHROPIC"\nmodel = "opus"\n'
        'version = "4.8"\ntier = "strong"\ncmd_template = "c -p {model}"\n'
        'notes = "note"\n\n'
    ),
    "docs/requirements/open-items.toml": (
        '[open_item.OI-1]\ntitle = "t"\nstatus = "pending"\nwi_refs = ["WI-1", "WI-2"]\n\n'
    ),
}


def test_a_writing_run_that_finds_no_loss_writes_every_registry_it_converts(
    tmp_path,
):
    """A tree whose need, spine and off-spine registries all convert clean:
    the writing run reports no finding and writes every converted registry
    beside its source, in the order it converts them, each holding the text
    its conversion emits and each re-read by the standard TOML reader. Its
    cells hold every type a column gives (WI-1085): reference arrays, an
    integer, an integer column's non-integer text and a string that reads as
    a number, each compared in its column's type and passing."""
    for rel, text in CLEAN_TREE.items():
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text(text, encoding="utf-8", newline="")
    findings, written = mc.convert(tmp_path, write=True)
    assert findings == [], findings
    assert [p.relative_to(tmp_path).as_posix() for p in written] == list(
        CLEAN_TREE_CONVERTED
    )
    for rel, text in CLEAN_TREE_CONVERTED.items():
        assert (tmp_path / rel).read_bytes() == text.encode("utf-8"), rel
        assert tomllib.loads(text), rel


# A row carrying two cells past its header, on the spine and off it, and the
# one line each branch prints for it. Two cells and one finding: the refusal
# line counts its LOSSY lines, not the cells they name.
PAST_HEADER = {
    "docs/requirements/system-requirements.csv": (
        "SR-ID,Title,Status\nSR-001,Adder,Accepted,a stray cell,another\n",
        "'SR-001': 2 cell(s) past the 3-column header",
    ),
    "docs/requirements/open-items.csv": (
        "OI-ID,Title,Status\nOI-1,t,pending,a stray cell,another\n",
        "'OI-1': 2 cell(s) past the 3-column header",
    ),
}


def test_a_spine_row_carrying_a_cell_past_its_header_is_refused_as_the_off_spine_branch_refuses_it(
    tmp_path, capsys
):
    """A spine row carrying cells past its header is a LOSSY finding naming
    the registry and the row, worded as the off-spine branch words it, and
    the run exits 1 writing nothing: neither the emitter nor the comparison,
    each walking the header, would see the cells past it."""
    for index, (rel, (text, lost)) in enumerate(PAST_HEADER.items()):
        root = tmp_path / str(index)
        (root / rel).parent.mkdir(parents=True)
        (root / rel).write_text(text, encoding="utf-8", newline="")
        assert mc.main(["--root", str(root)]) == 1, rel
        assert capsys.readouterr().err.splitlines() == [
            "migrate_carrier: LOSSY - {}: {}".format(rel, lost),
            "migrate_carrier: REFUSED - 1 cell(s) did not survive the round-trip",
        ], rel
        assert list(root.rglob("*.toml")) == [], rel
        assert (root / rel).read_text(encoding="utf-8") == text, rel


# Each class of corruption SR-147 names, planted into the emitted text of one
# spine registry: (the emitted text, what it becomes, the cell, the finding).
# Each re-typed plant keeps the cell's text, so only the type judgment sees it.
SR_147_CSV = (
    "SR-ID,Title,Requirement,SN-Refs,Phase,Priority,Status\n"
    "SR-001,Addition,The system shall add two numbers.,SN-001;SN-002,3,1,Accepted\n"
)
SR_147_CLASSES = {
    "dropped": ('title = "Addition"\n', "", "title", "'Addition' -> ''"),
    "truncated": (
        "add two numbers.",
        "add two",
        "requirement",
        "'The system shall add two numbers.' -> 'The system shall add two'",
    ),
    "retyped-integer": (
        "phase = 3\n",
        'phase = "3"\n',
        "phase",
        "re-typed, expected an integer and re-read a string '3'",
    ),
    "retyped-reference": (
        'sn_refs = ["SN-001", "SN-002"]',
        'sn_refs = "SN-001;SN-002"',
        "sn_refs",
        "re-typed, expected an array of references and re-read a string "
        "'SN-001;SN-002'",
    ),
    "merged-reference": (
        'sn_refs = ["SN-001", "SN-002"]',
        'sn_refs = ["SN-001 SN-002"]',
        "sn_refs",
        "re-typed, expected an array of references and re-read an array holding a "
        "string that is not one reference ['SN-001 SN-002']",
    ),
    "retyped-text": (
        'priority = "1"',
        "priority = 1",
        "priority",
        "re-typed, expected a string and re-read an integer 1",
    ),
    "reordered": (
        'sn_refs = ["SN-001", "SN-002"]',
        'sn_refs = ["SN-002", "SN-001"]',
        "sn_refs",
        "'SN-001;SN-002' -> 'SN-002;SN-001'",
    ),
}


@pytest.mark.parametrize(
    "emitted,planted,cell,lost", list(SR_147_CLASSES.values()), ids=list(SR_147_CLASSES)
)
def test_each_corruption_class_sr_147_names_is_refused_exit_1_writing_nothing(
    tmp_path, monkeypatch, capsys, emitted, planted, cell, lost
):
    """A cell dropped, truncated, re-typed (an integer re-read as a string, a
    reference array re-read as one string or with an element merging two
    references, a string re-read as an integer) or re-ordered is refused: one
    LOSSY line naming the registry, the row and the cell (a re-typed cell's
    naming both types), the refusal counting it, exit 1, nothing written."""
    src = tmp_path / "docs" / "requirements" / "system-requirements.csv"
    src.parent.mkdir(parents=True)
    src.write_text(SR_147_CSV, encoding="utf-8")
    real = mc.rows_to_toml
    monkeypatch.setattr(
        mc, "rows_to_toml", lambda *a, **k: real(*a, **k).replace(emitted, planted)
    )
    assert mc.main(["--root", str(tmp_path)]) == 1
    assert capsys.readouterr().err.splitlines() == [
        "migrate_carrier: LOSSY - docs/requirements/system-requirements.csv "
        "SR-001.{}: {}".format(cell, lost),
        "migrate_carrier: REFUSED - 1 cell(s) did not survive the round-trip",
    ]
    assert not src.with_suffix(".toml").exists()
    assert src.read_text(encoding="utf-8") == SR_147_CSV


# A row with an empty id cell, on the spine and off it, and the one line each
# branch prints for it. Each follows a keyed row whose quoted cell spans two
# lines and a line of nothing but separators, and spans two lines itself, so
# the line named is the file's line the row starts on (the spine's after a
# preamble line its reader cuts).
EMPTY_ID = {
    "docs/requirements/system-requirements.csv": (
        "# a preamble line\n"
        "SR-ID,Title,Status\n"
        'SR-001,"Adder\nsecond line",Accepted\n'
        ",,\n"
        ',"Orphan\nsecond line",Accepted\n',
        "line 6: a row with an empty SR-ID cell",
    ),
    "docs/requirements/open-items.csv": (
        "OI-ID,Title,Status\n"
        'OI-1,"t\nsecond line",pending\n'
        ",,\n"
        ',"orphan\nsecond line",pending\n',
        "line 5: a row with an empty OI-ID cell",
    ),
}


def test_a_row_with_an_empty_id_cell_is_refused_on_both_branches_and_a_line_of_separators_is_skipped(
    tmp_path, capsys
):
    """A row whose id cell is empty while another of its cells holds text is
    a LOSSY finding naming the registry and the line the row starts on, worded
    the same on the spine as off it, and the run exits 1 writing nothing: each
    branch keyed only the rows carrying an id, so the row and its cells were
    dropped with no finding. A line of nothing but separators is still no row
    and no finding."""
    for index, (rel, (text, lost)) in enumerate(EMPTY_ID.items()):
        root = tmp_path / str(index)
        (root / rel).parent.mkdir(parents=True)
        (root / rel).write_text(text, encoding="utf-8", newline="")
        assert mc.main(["--root", str(root)]) == 1, rel
        captured = capsys.readouterr()
        assert "{} -> ".format(rel) in captured.out and "(1 rows, " in captured.out
        assert captured.err.splitlines() == [
            "migrate_carrier: LOSSY - {}: {}".format(rel, lost),
            "migrate_carrier: REFUSED - 1 cell(s) did not survive the round-trip",
        ], rel
        assert list(root.rglob("*.toml")) == [], rel
        assert (root / rel).read_text(encoding="utf-8") == text, rel


# An integer column's padded cells, an integer and a text that does not read as
# one, and what the conversion writes for them: each without its padding.
PADDED_CSV = (
    "SR-ID,Title,Phase,Status\n"
    "SR-001,Adder, 3 ,Accepted\n"
    "SR-002,Later, later ,Accepted\n"
)
PADDED_TOML = (
    '[requirement.SR-001]\ntitle = "Adder"\nphase = 3\nstatus = "Accepted"\n\n'
    '[requirement.SR-002]\ntitle = "Later"\nphase = "later"\nstatus = "Accepted"\n\n'
)


def test_a_padded_integer_cell_converts_without_its_padding_and_no_finding(
    tmp_path, capsys
):
    """The conversion writes an integer column's cell without the whitespace
    around it, as an integer or as its text, and the comparison trims the
    source cell the same way, so a padded cell that survives is no finding:
    the run reports the round trip clean and writes the registry."""
    src = tmp_path / "docs" / "requirements" / "system-requirements.csv"
    src.parent.mkdir(parents=True)
    src.write_text(PADDED_CSV, encoding="utf-8")
    assert mc.main(["--root", str(tmp_path)]) == 0
    captured = capsys.readouterr()
    assert captured.err == ""
    assert "migrate_carrier: round-trip clean." in captured.out
    assert src.with_suffix(".toml").read_text(encoding="utf-8") == PADDED_TOML


# The same padded cells with the emitted value changed: (the emitted text, what
# it becomes, the finding after the registry). The comparison quotes the source
# cell as it compared it, trimmed, and trims the source side only.
PADDED_LOSSES = {
    "changed": ("phase = 3\n", "phase = 4\n", "SR-001.phase: '3' -> '4'"),
    "dropped": ("phase = 3\n", "", "SR-001.phase: '3' -> ''"),
    "retyped": (
        "phase = 3\n",
        'phase = "3"\n',
        "SR-001.phase: re-typed, expected an integer and re-read a string '3'",
    ),
    "truncated": (
        'phase = "later"',
        'phase = "late"',
        "SR-002.phase: 'later' -> 'late'",
    ),
    "repadded": (
        'phase = "later"',
        'phase = " later "',
        "SR-002.phase: 'later' -> ' later '",
    ),
}


@pytest.mark.parametrize(
    "emitted,planted,lost", list(PADDED_LOSSES.values()), ids=list(PADDED_LOSSES)
)
def test_a_padded_integer_cell_whose_value_does_not_survive_is_still_refused(
    tmp_path, monkeypatch, capsys, emitted, planted, lost
):
    """A padded integer cell whose value is changed, dropped, re-typed,
    truncated or re-read with whitespace around it is refused: one LOSSY line
    naming the registry, the row and the cell, the source quoted trimmed, the
    refusal counting it, exit 1, nothing written."""
    src = tmp_path / "docs" / "requirements" / "system-requirements.csv"
    src.parent.mkdir(parents=True)
    src.write_text(PADDED_CSV, encoding="utf-8")
    real = mc.rows_to_toml
    monkeypatch.setattr(
        mc, "rows_to_toml", lambda *a, **k: real(*a, **k).replace(emitted, planted)
    )
    assert mc.main(["--root", str(tmp_path)]) == 1
    assert capsys.readouterr().err.splitlines() == [
        "migrate_carrier: LOSSY - docs/requirements/system-requirements.csv " + lost,
        "migrate_carrier: REFUSED - 1 cell(s) did not survive the round-trip",
    ]
    assert not src.with_suffix(".toml").exists()
    assert src.read_text(encoding="utf-8") == PADDED_CSV
