"""gen_okf.py — the OKF knowledge-bundle export (Thread 48).

The bundle is a generated view, never a parallel source of truth: what matters
is that it is deterministic (byte-stable --check), complete (one concept per
real registry row, frontmatter typed, graph links resolving), self-pruning
(a deleted row's file goes away; a stray hand-added file reads as stale), and
free for non-adopters (placeholder-only registries are vacuous; [checks] okf_export
`off` silences). Exercised over the conftest minimal project.

Implements: TC-042
"""

import json

import llr_tree_fixtures as tree_fx
from conftest import (
    SCRIPTS,
    load_script,
    make_minimal_project,
    run_py,
    set_process_key,
)


def okf(root, *args):
    return run_py([SCRIPTS / "gen_okf.py", *args], cwd=root)


def bundle(root):
    return root / "docs" / "okf"


def test_bundle_generates_typed_linked_concepts(scaffold):
    make_minimal_project(scaffold)
    proc = okf(scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    sr = (bundle(scaffold) / "system-requirements" / "SR-001.md").read_text(
        encoding="utf-8"
    )
    assert sr.startswith("---\n")
    assert 'type: "System Requirement"' in sr
    assert 'resource: "docs/requirements/system-requirements.csv (SR-001)"' in sr
    # The graph as markdown links: up to the SN, down to LLR and TC.
    assert "[SN-001](../stakeholder-needs/SN-001.md)" in sr
    assert "[LLR-001](../low-level-requirements/LLR-001.md)" in sr
    assert "[TC-001](../test-cases/TC-001.md)" in sr
    # Progressive disclosure + the spec pin.
    index = (bundle(scaffold) / "index.md").read_text(encoding="utf-8")
    assert "[system-requirements](system-requirements/index.md)" in index
    assert (bundle(scaffold) / "UPSTREAM.md").exists()
    # No wall-clock anywhere: determinism is the freshness gate's foundation.
    assert "timestamp" not in sr


def test_generation_is_deterministic_and_check_gates_staleness(scaffold):
    make_minimal_project(scaffold)
    assert okf(scaffold).returncode == 0
    sr_file = bundle(scaffold) / "system-requirements" / "SR-001.md"
    first = sr_file.read_bytes()
    again = okf(scaffold)
    assert again.returncode == 0 and "already up to date" in again.stdout
    assert sr_file.read_bytes() == first
    assert okf(scaffold, "--check").returncode == 0
    # Edit a registry without regenerating -> stale, named actionably.
    srs = scaffold / "docs" / "requirements" / "system-requirements.csv"
    srs.write_text(
        srs.read_text(encoding="utf-8").replace("Addition", "Summation"),
        encoding="utf-8",
    )
    stale = okf(scaffold, "--check")
    assert stale.returncode == 1 and "STALE" in stale.stderr
    assert okf(scaffold).returncode == 0
    assert okf(scaffold, "--check").returncode == 0


def test_write_mode_prunes_and_check_flags_extras(scaffold):
    # A hand-added file inside the generated bundle is drift: --check flags it,
    # the write mode prunes it (the bundle is never hand-maintained).
    make_minimal_project(scaffold)
    assert okf(scaffold).returncode == 0
    stray = bundle(scaffold) / "hand-edited.md"
    stray.write_text("not generated\n", encoding="utf-8")
    assert okf(scaffold, "--check").returncode == 1
    assert okf(scaffold).returncode == 0
    assert not stray.exists()


def test_placeholder_only_scaffold_is_vacuous(scaffold):
    # The fresh scaffold carries only -000 rows: nothing is emitted and --check
    # passes out of the box (the ruled requirement that a fresh scaffold passes).
    proc = okf(scaffold, "--check")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "vacuously clean" in proc.stdout
    assert not bundle(scaffold).exists()


def test_opt_out_silences(scaffold):
    # `off` short-circuits before any generation or comparison — even a stale
    # (here: registry-edited) bundle no longer gates, and nothing is written.
    make_minimal_project(scaffold)
    srs = scaffold / "docs" / "requirements" / "system-requirements.csv"
    srs.write_text(
        srs.read_text(encoding="utf-8").replace("Addition", "Summation"),
        encoding="utf-8",
    )
    set_process_key(scaffold, "checks", "okf_export", False)
    proc = okf(scaffold, "--check")
    assert proc.returncode == 0 and "off" in proc.stdout


def _edit_sr_registry(root):
    srs = root / "docs" / "requirements" / "system-requirements.csv"
    srs.write_text(
        srs.read_text(encoding="utf-8").replace("Addition", "Summation"),
        encoding="utf-8",
    )


def test_front_matter_scalars_are_json_strings(scaffold):
    # Each front-matter value is a JSON string, which YAML reads as a scalar:
    # a cell holding a double quote, a backslash and a non-ASCII letter reads
    # back from its line through a JSON parser, escapes and all.
    make_minimal_project(scaffold)
    title = 'Adds "two" a\\b café'
    srs = scaffold / "docs" / "requirements" / "system-requirements.csv"
    srs.write_text(
        srs.read_text(encoding="utf-8").replace(
            "SR-001,Addition,", 'SR-001,"Adds ""two"" a\\b café",'
        ),
        encoding="utf-8",
    )
    assert okf(scaffold).returncode == 0
    sr = (bundle(scaffold) / "system-requirements" / "SR-001.md").read_text(
        encoding="utf-8"
    )
    (line,) = [ln for ln in sr.splitlines() if ln.startswith("title: ")]
    assert json.loads(line[len("title: ") :]) == title
    assert '\\"two\\"' in line and "\\\\" in line and "\\u00e9" in line


def test_check_trips_on_a_guide_edit_and_a_missing_bundle_file(scaffold):
    # The freshness check fails after an edit that changes a guide's derived
    # title, after one that changes its derived summary, and on a deleted
    # bundle file, naming each, and passes again after regeneration.
    make_minimal_project(scaffold)
    assert okf(scaffold, "--check").returncode == 0
    flows = scaffold / "docs" / "runtime-flows.md"
    lines = flows.read_text(encoding="utf-8").splitlines()
    first_heading = next(ln for ln in lines if ln.startswith("# "))
    first_prose = next(
        ln.strip()
        for ln in lines
        if ln.strip() and not ln.startswith(("#", "|", "<!--", "-", ">", "`"))
    )
    guide = bundle(scaffold) / "process-guides" / "runtime-flows.md"
    for old, new, derived in (
        (first_heading, first_heading + " Retitled", "Retitled"),
        (first_prose, first_prose + " Edited.", "Edited."),
    ):
        assert derived not in guide.read_text(encoding="utf-8")
        flows.write_text(
            flows.read_text(encoding="utf-8").replace(old, new, 1), encoding="utf-8"
        )
        stale = okf(scaffold, "--check")
        assert stale.returncode == 1, stale.stdout + stale.stderr
        assert "STALE - docs/okf/process-guides/runtime-flows.md" in stale.stderr
        assert okf(scaffold).returncode == 0
        # The edit landed inside the derived title or summary: the
        # regenerated guide carries it.
        assert derived in guide.read_text(encoding="utf-8"), derived
        assert okf(scaffold, "--check").returncode == 0
    (bundle(scaffold) / "system-requirements" / "SR-001.md").unlink()
    missing = okf(scaffold, "--check")
    assert missing.returncode == 1, missing.stdout + missing.stderr
    assert "STALE - docs/okf/system-requirements/SR-001.md" in missing.stderr
    assert okf(scaffold).returncode == 0
    assert okf(scaffold, "--check").returncode == 0


def test_the_legacy_opt_out_file_silences_only_with_no_declared_choice(scaffold):
    # With no bundle choice declared in the process settings, the legacy
    # one-word file reading off silences even a stale bundle; a declared
    # choice overrides that file.
    make_minimal_project(scaffold)
    policy = scaffold / "docs" / "process.toml"
    text = policy.read_text(encoding="utf-8")
    assert text.count("\nokf_export = true\n") == 1, "the premise: one declaration"
    policy.write_text(text.replace("\nokf_export = true\n", "\n"), encoding="utf-8")
    (scaffold / "docs" / "okf-export").write_text("off\n", encoding="utf-8")
    _edit_sr_registry(scaffold)
    silenced = okf(scaffold, "--check")
    assert silenced.returncode == 0 and "off" in silenced.stdout, silenced.stdout
    set_process_key(scaffold, "checks", "okf_export", True)
    declared = okf(scaffold, "--check")
    assert declared.returncode == 1 and "STALE" in declared.stderr


def test_process_guides_emit_with_derived_summaries(scaffold):
    # Layer B2: a real-spine repo also gets Process Guide concepts for its
    # process docs — typed, resource-linked, the summary DERIVED from the doc
    # (not hand-authored), the source left untouched.
    make_minimal_project(scaffold)
    proc = okf(scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    guide = bundle(scaffold) / "process-guides" / "runtime-flows.md"
    assert guide.exists()
    text = guide.read_text(encoding="utf-8")
    assert 'type: "Process Guide"' in text
    assert 'resource: "docs/runtime-flows.md"' in text
    assert (
        "[docs/runtime-flows.md](../../../docs/runtime-flows.md)" in text
    )  # source link
    # The summary is the doc's own first prose line, proving derivation.
    arch = scaffold / "docs" / "runtime-flows.md"
    first_prose = next(
        ln.strip()
        for ln in arch.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.startswith(("#", "|", "<!--", "-", ">", "`"))
    )
    assert first_prose[:40] in text
    # The root index lists the new tier; the source doc is unmodified (B1 not B2).
    assert "process-guides" in (bundle(scaffold) / "index.md").read_text(
        encoding="utf-8"
    )
    assert "type:" not in arch.read_text(encoding="utf-8").splitlines()[0]


def test_a_leading_html_comment_block_never_becomes_the_guide_summary(scaffold):
    # OI-67: a Markdown owner carries its `Contracts:` header as the FIRST HTML
    # comment in the file, spanning lines. The summary is DERIVED from the
    # doc's first prose paragraph, and the comment's interior is not prose —
    # skipping only its first line made a seam definition the guide's summary.
    make_minimal_project(scaffold)
    doc = scaffold / "docs" / "runtime-flows.md"
    doc.write_text(
        "<!--\n"
        "Contracts: IF-950 — the seam this file declares.\n"
        "\n"
        "Contract IF-950: THE CONTRACT BODY, which is not a summary.\n"
        "-->\n"
        "\n"
        "# Runtime flows\n"
        "\n"
        "The real first paragraph of the document.\n"
        + doc.read_text(encoding="utf-8").split("\n", 1)[1],
        encoding="utf-8",
    )
    from conftest import load_script

    okf_mod = load_script("gen_okf")
    title, summary = okf_mod._doc_title_and_summary(doc)
    assert title == "Runtime flows"
    assert summary.startswith("The real first paragraph")
    assert "THE CONTRACT BODY" not in summary
    # A one-line comment still reads as before.
    doc.write_text("<!-- one line -->\n# T\n\nPara.\n", encoding="utf-8")
    assert okf_mod._doc_title_and_summary(doc) == ("T", "Para.")


def test_a_comment_is_a_SPAN_so_the_rest_of_its_line_is_still_read(scaffold):
    # The whole-line skip lost everything after a `-->`: a doc whose contract
    # header shares a line with its heading had NO title in its Process Guide,
    # and a paragraph after a multi-line close was dropped the same way. A
    # comment is a span — what the line states outside it is read like any
    # other line.
    make_minimal_project(scaffold)
    doc = scaffold / "docs" / "runtime-flows.md"
    from conftest import load_script

    okf_mod = load_script("gen_okf")

    def read(text):
        doc.write_text(text, encoding="utf-8")
        return okf_mod._doc_title_and_summary(doc)

    assert read("<!-- hidden --> # Real\nPara\n") == ("Real", "Para")
    # Text after the close of a MULTI-LINE comment is read too.
    assert read("<!--\nContracts: IF-950\n--> # Real\n\nPara text.\n") == (
        "Real",
        "Para text.",
    )
    # Several spans on one line reduce to what is left between and after them.
    assert read("<!-- a --> <!-- b --> text\n") == ("", "text")
    # The cases that already held keep holding: two leading comments, a comment
    # after a blank, comment-only, an unclosed comment (nothing after it is
    # prose), and a `#` heading INSIDE a comment (never the title).
    assert read("<!-- a -->\n<!-- b -->\n# T\n\nPara.\n") == ("T", "Para.")
    assert read("\n<!-- c -->\n# T\n\nPara.\n") == ("T", "Para.")
    assert read("<!-- only -->\n") == ("", "")
    assert read("<!-- unclosed\n# T\nPara\n") == ("", "")
    assert read("<!--\n# not a heading\n-->\n# T\n\nPara.\n") == ("T", "Para.")
    # ...and frontmatter is still stripped ahead of all of it.
    assert read('---\ntype: "x"\n---\n# T\n\nPara.\n') == ("T", "Para.")


def test_process_guides_skip_absent_docs(scaffold):
    # A doc a given repo doesn't carry is skipped (like the off-spine tiers), so
    # the shipped candidate list is generous without minting dangling concepts.
    make_minimal_project(scaffold)
    assert not (scaffold / "docs" / "plan.md").exists() or True
    assert okf(scaffold).returncode == 0
    # docs/interfaces.md is not a scaffolded doc -> no such guide.
    assert not (bundle(scaffold) / "process-guides" / "interfaces.md").exists()


def test_process_guides_absent_on_vacuous_scaffold(scaffold):
    # The vacuity gate: process docs exist in a fresh scaffold, but with only
    # placeholder registries nothing is emitted at all — so a fresh scaffold still passes
    # and the zero-cost opt-out holds (guides ride the real-spine gate).
    proc = okf(scaffold, "--check")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert not bundle(scaffold).exists()


def test_malformed_id_is_ignored_not_path_escape(scaffold):
    # A4: an id that isn't PREFIX-<digits> (a crafted traversal id) is not
    # turned into a path component — it's simply skipped, like trace.py's
    # integrity rule. The real rows still export.
    make_minimal_project(scaffold)
    srs = scaffold / "docs" / "requirements" / "system-requirements.csv"
    srs.write_text(
        srs.read_text(encoding="utf-8")
        + 'SR-/../../evil,Bad,SN-001,"x",R,"y",,M,Test,Accepted\n',
        encoding="utf-8",
    )
    proc = okf(scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert (bundle(scaffold) / "system-requirements" / "SR-001.md").exists()
    assert not (scaffold / "docs" / "evil.md").exists()


def test_an_IF_one_pager_exports_the_live_acceptance_value(scaffold):
    # WI-442 REVIEW-A: the generator kept reading the RETIRED `Stability`
    # column after the Approval migration, so every IF one-pager shipped
    # `tags: []` while the row's `status` cell — the tier's one maturity
    # field — was exported nowhere. The export must carry the live value.
    make_minimal_project(scaffold)
    req = scaffold / "docs" / "requirements"
    (req / "interfaces.toml").write_text(
        '[interface.IF-001]\nname = "Seam"\nowner = "src/demo"\n'
        'consumers = ["external:downstream"]\nchannel = "call"\n'
        'data = "0 pass | 1 fail"\nstatus = "Drafted"\n',
        encoding="utf-8",
    )
    assert okf(scaffold).returncode == 0
    page = (bundle(scaffold) / "interfaces" / "IF-001.md").read_text(encoding="utf-8")
    assert 'tags: ["Drafted"]' in page


def test_prune_removes_emptied_tier_directory(scaffold):
    # A7: deleting the last row of a tier leaves no empty directory behind.
    make_minimal_project(scaffold)
    req = scaffold / "docs" / "requirements"
    (req / "interfaces.toml").write_text(
        '[interface.IF-001]\nname = "Seam"\nowner = "src/demo"\n'
        'consumers = ["external:downstream"]\nchannel = "call"\n'
        'status = "Accepted"\n',
        encoding="utf-8",
    )
    assert okf(scaffold).returncode == 0
    assert (bundle(scaffold) / "interfaces").is_dir()
    (req / "interfaces.toml").write_text("", encoding="utf-8")
    assert okf(scaffold).returncode == 0
    assert not (bundle(scaffold) / "interfaces").exists()
    # LLR-039: a registry the repository does not carry at all contributes no
    # file and no index entry for its tier, and the run goes on without it.
    (req / "interfaces.toml").unlink()
    proc = okf(scaffold)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert not (bundle(scaffold) / "interfaces").exists()
    index = (bundle(scaffold) / "index.md").read_text(encoding="utf-8")
    assert "interfaces/index.md" not in index
    assert (bundle(scaffold) / "system-requirements" / "SR-001.md").is_file()


def test_generated_banner_on_every_file_type(scaffold):
    # WI-066: every emitted file self-identifies as a generated reference copy
    # with a one-line, source-slotted GENERATED banner immediately after the
    # frontmatter (or first, in the frontmatter-less UPSTREAM.md).
    make_minimal_project(scaffold)
    assert okf(scaffold).returncode == 0
    b = bundle(scaffold)
    lead = "> **GENERATED — a reference copy, not the source of truth.**"

    # A concept file: banner right after the frontmatter, naming its exact source.
    sr = (b / "system-requirements" / "SR-001.md").read_text(encoding="utf-8")
    lines = sr.splitlines()
    close = lines.index("---", 1)  # the closing frontmatter fence
    assert lines[close + 1].startswith(lead)
    assert "docs/requirements/system-requirements.csv (SR-001)" in lines[close + 1]
    assert (
        "docs/process.toml [checks] okf_export = false silences the layer"
        in lines[close + 1]
    )
    assert lines[close + 2] == ""  # blank line before the heading
    assert lines[close + 3].startswith("# SR-001")

    # A tier index names its tier's registry.
    idx = (b / "system-requirements" / "index.md").read_text(encoding="utf-8")
    head = idx.split("\n# ")[0]
    assert lead in head
    assert "docs/requirements/system-requirements.csv" in head

    # The root index states it exactly once (the old routing prose is absorbed).
    root = (b / "index.md").read_text(encoding="utf-8")
    assert root.count(lead) == 1
    assert "the spine registries and the process docs" in root
    assert "Generated from the spine registries" not in root

    # A process guide names the summarized source doc.
    guide = (b / "process-guides" / "runtime-flows.md").read_text(encoding="utf-8")
    assert "Derived from docs/runtime-flows.md by scripts/gen_okf.py" in guide

    # UPSTREAM has no frontmatter: the banner is its first line, stated once.
    up = (b / "UPSTREAM.md").read_text(encoding="utf-8")
    assert up.splitlines()[0].startswith(lead)
    assert up.count(lead) == 1

    # The banner introduces no clock, and the bundle stays byte-stable under --check.
    assert "timestamp" not in sr
    assert okf(scaffold, "--check").returncode == 0


def test_okf_step_wired_at_g3(scaffold):
    # The harness carries the freshness gate like arch-map/trajectory-map.
    from conftest import load_script

    check = load_script("check")
    allg = check.steps(80, "full", "all")
    cmd = next(s[2] for s in allg if s[0] == "okf")
    assert any("gen_okf.py" in str(t) for t in cmd) and "--check" in cmd
    # ONE RUNG since WI-498 slice 2: the generated-view family runs from the
    # Impl rung on, where the plan has stopped forming and the view can be
    # held to its regeneration.
    threshold = next(s[3] for s in allg if s[0] == "okf")
    assert threshold == "DevStg-Impl"


# --- WI-1025: the bundle bodies' clauses, moved to LLR-039 --------------------


def _bundle_bytes(root):
    return {
        p.relative_to(root).as_posix(): p.read_bytes()
        for p in sorted(bundle(root).rglob("*"))
        if p.is_file()
    }


def test_the_freshness_check_writes_nothing(scaffold):
    make_minimal_project(scaffold)
    assert okf(scaffold).returncode == 0
    (bundle(scaffold) / "system-requirements" / "SR-001.md").unlink()
    srs = scaffold / "docs" / "requirements" / "system-requirements.csv"
    srs.write_text(
        srs.read_text(encoding="utf-8").replace("Addition", "Summation"),
        encoding="utf-8",
    )
    before = _bundle_bytes(scaffold)
    stale = okf(scaffold, "--check")
    assert stale.returncode == 1, stale.stdout + stale.stderr
    assert _bundle_bytes(scaffold) == before, "the check wrote to the bundle"


def test_every_link_resolves_and_an_index_lists_its_rows_sorted(scaffold):
    import re

    make_minimal_project(scaffold)
    srs = scaffold / "docs" / "requirements" / "system-requirements.csv"
    head, first = srs.read_text(encoding="utf-8").splitlines()[:2]
    later = first.replace("SR-001", "SR-010").replace("Addition", "Subtraction")
    srs.write_text("\n".join([head, later, first]) + "\n", encoding="utf-8")
    assert okf(scaffold).returncode == 0
    root = bundle(scaffold)
    dangling = []
    for page in sorted(root.rglob("*.md")):
        for target in re.findall(
            r"\]\(([^)#\s]+)(?:#[^)]*)?\)", page.read_text(encoding="utf-8")
        ):
            if "://" in target:
                continue
            if not (page.parent / target).resolve().exists():
                dangling.append("{} -> {}".format(page.relative_to(root), target))
    assert dangling == [], dangling
    index = (root / "system-requirements" / "index.md").read_text(encoding="utf-8")
    listed = re.findall(r"\]\((SR-\d+)\.md\)", index)
    assert listed == ["SR-001", "SR-010"], listed


# --- WI-1025 slice 2 follow-up: LLR-039's body and guide-summary clauses ------
# In process over the requirement-tree fixture's TOML registries: `emit` is a
# pure function of the directory, so no scaffold and no subprocess.


def _concept_body(page):
    """A concept file's body: what follows its `# <id> — <title>` heading,
    after the front matter and the GENERATED banner."""
    return page.split("\n\n# ", 1)[1].split("\n", 1)[1]


# Each tier's file, and the prose cells of its row the fixture writes.
_PROSE = [
    (
        "stakeholder-needs/SN-001.md",
        (
            "Reviewers move records.",
            "Records live in two tools.",
            "A moved record reads the same.",
        ),
    ),
    (
        "system-requirements/SR-001.md",
        (
            "The kit shall export the records a reviewer selects.",
            "Reviewers read records outside the tool.",
            "A selected record appears in the export.",
        ),
    ),
    (
        "low-level-requirements/LLR-001.md",
        ("Selects the rows, then hands them to the writer.",),
    ),
    ("test-cases/TC-001.md", ("Run the case.", "It passes.")),
]


def test_each_bundle_files_body_is_its_rows_prose(tmp_path):
    """Implements: TC-042"""
    # LLR-039: "each file's ... body the row's prose". The front matter repeats
    # some cells, so each prose cell is looked for in the body alone.
    gen_okf = load_script("gen_okf")
    out = gen_okf.emit(tree_fx.write(tmp_path))
    for rel, cells in _PROSE:
        body = _concept_body(out[rel])
        missing = [cell for cell in cells if cell not in body]
        assert missing == [], (rel, missing, body)


def test_a_guides_summary_and_title_strip_inline_links(tmp_path):
    """Implements: TC-042"""
    # LLR-039: a guide's "title and summary taken from its first heading and
    # paragraph, inline links stripped so nothing dangles". Each link and
    # image keeps its visible text and loses its target.
    gen_okf = load_script("gen_okf")
    root = tree_fx.write(tmp_path)
    (root / "docs" / "runtime-flows.md").write_text(
        "# Runtime [flows](flows-detail.md)\n\n"
        "The flows run as [the plan](plan.md) says, drawn in\n"
        "![a figure](fig.png) and kept by [the log][log].\n\n"
        "[log]: log.md\n",
        encoding="utf-8",
    )
    page = gen_okf.emit(root)["process-guides/runtime-flows.md"]
    summary = "The flows run as the plan says, drawn in a figure and kept by the log."
    assert "**Summary.** {}".format(summary) in page, page
    assert (
        'title: "Runtime flows"' in page and "# runtime-flows — Runtime flows" in page
    )
    derived = [
        ln
        for ln in page.splitlines()
        if ln.startswith(("title: ", "description: ", "**Summary.**", "# "))
    ]
    for target in ("flows-detail.md", "plan.md", "fig.png", "log.md", "]("):
        assert not [ln for ln in derived if target in ln], (target, derived)
