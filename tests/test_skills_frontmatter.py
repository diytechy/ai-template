"""gen_skills_index.py: the skills check's frontmatter limits and link check (WI-1155).

A skill loads in every agent only when its frontmatter meets the agentskills.io
limits: a `name` that is its folder and kebab-case, a description of at most
1,024 characters, a compatibility note of at most 500. The check refuses each
breach, a frontmatter block that is not opened and closed, a validated field
written in a form the reader does not support, and a relative link that names no
file from the copy it sits in.
"""

import pytest
from conftest import KIT, ROOT, load_script

pytestmark = pytest.mark.smoke

SKILLS = KIT / "skills"
FLOOR_TEXT = "x" * 100
PLAIN_COLON = "a plain scalar with a colon before a space or its line's end"
BLOCK_STRAY = "a block scalar with a line indented less than its content"


def _skill(skills, folder, front, body="body\n"):
    d = skills / folder
    d.mkdir(parents=True, exist_ok=True)
    (d / "SKILL.md").write_text(front + body, encoding="utf-8", newline="\n")
    return d / "SKILL.md"


def _front(name="one", description=FLOOR_TEXT, extra=""):
    return "---\nname: {}\ndescription: {}\n{}---\n".format(name, description, extra)


def _main(gen, monkeypatch, *argv):
    monkeypatch.setattr("sys.argv", ["gen_skills_index.py", *[str(a) for a in argv]])
    try:
        gen.main()
    except SystemExit as exit_:
        return exit_.code
    return 0


def _check(gen, monkeypatch, capsys, skills):
    """Regenerate where the generator can, then run the check: an exit code
    and the REFUSED lines it printed."""
    try:
        _main(gen, monkeypatch, "--skills", skills)
    except ValueError:
        pass  # the generator raises on a name it cannot index; the check speaks
    capsys.readouterr()
    code = _main(gen, monkeypatch, "--skills", skills, "--check")
    err = capsys.readouterr().err
    return code, [ln for ln in err.splitlines() if "REFUSED" in ln]


# --- TC-821: the frontmatter reader -------------------------------------------


def test_a_skill_with_no_opening_fence_is_refused(tmp_path, monkeypatch, capsys):
    """Implements: TC-821"""
    gen = load_script("gen_skills_index")
    skills = tmp_path / "skills"
    _skill(skills, "one", "\n" + _front())
    code, refused = _check(gen, monkeypatch, capsys, skills)
    assert code == 1
    assert refused == [
        "gen_skills_index: REFUSED - one: frontmatter not opened: "
        "the first line is not '---'"
    ]


def test_an_unclosed_frontmatter_is_refused(tmp_path, monkeypatch, capsys):
    """Implements: TC-821"""
    gen = load_script("gen_skills_index")
    skills = tmp_path / "skills"
    _skill(skills, "one", "---\nname: one\ndescription: " + FLOOR_TEXT + "\n")
    code, refused = _check(gen, monkeypatch, capsys, skills)
    assert code == 1
    assert refused == [
        "gen_skills_index: REFUSED - one: frontmatter not closed: "
        "no '---' line ends the block"
    ]


def test_the_reader_reads_quoted_scalars():
    """Implements: TC-821"""
    gen = load_script("gen_skills_index")
    fm = gen.parse_frontmatter(
        "---\n"
        "name: 'one'\n"
        "description: 'it''s # not a comment'  # a comment\n"
        'compatibility: "say \\"hi\\"\\tthen # stop" # a comment\n'
        "---\n"
    )
    assert fm["name"] == "one"
    assert fm["description"] == "it's # not a comment"
    assert fm["compatibility"] == 'say "hi"\tthen # stop'


def test_a_comment_after_a_plain_value_is_not_part_of_it():
    """Implements: TC-821"""
    gen = load_script("gen_skills_index")
    fm = gen.parse_frontmatter(
        "---\nname: one # the folder\ndescription: a#b c # tail\n---\n"
    )
    assert fm["name"] == "one"
    assert fm["description"] == "a#b c"


def test_a_comment_only_value_reads_as_empty(tmp_path, monkeypatch, capsys):
    """Implements: TC-821"""
    gen = load_script("gen_skills_index")
    assert (
        gen.parse_frontmatter("---\nname: one\ndescription: # todo\n---\n")[
            "description"
        ]
        == ""
    )
    skills = tmp_path / "skills"
    _skill(skills, "one", "---\nname: one\ndescription: # todo\n---\n")
    code, refused = _check(gen, monkeypatch, capsys, skills)
    assert code == 1
    assert refused == [
        "gen_skills_index: REFUSED - one: description is missing or blank"
    ]


def test_comment_lines_between_keys_are_skipped(tmp_path, monkeypatch, capsys):
    """Implements: TC-821"""
    gen = load_script("gen_skills_index")
    front = (
        "---\n# leading\nname: one\n# name: two\n  # description: short\n"
        "description: {}\n# compatibility: x\n---\n"
    )
    fm = gen.parse_frontmatter(front.format(FLOOR_TEXT))
    assert fm == {"name": "one", "description": FLOOR_TEXT}
    skills = tmp_path / "skills"
    _skill(skills, "one", front.format(FLOOR_TEXT))
    assert _check(gen, monkeypatch, capsys, skills) == (0, [])


@pytest.mark.parametrize(
    "header, expected",
    [
        ("|", "first\n# kept\n\nlast\n"),
        ("|-", "first\n# kept\n\nlast"),
        ("|+", "first\n# kept\n\nlast\n\n"),
        (">", "first # kept\nlast\n"),
        (">-", "first # kept\nlast"),
        (">+", "first # kept\nlast\n\n"),
        ("|2-", "first\n# kept\n\nlast"),
        ("|1-", " first\n # kept\n\n last"),
    ],
)
def test_block_scalars_keep_a_hash_line_as_content(header, expected):
    """Implements: TC-821"""
    gen = load_script("gen_skills_index")
    fm = gen.parse_frontmatter(
        "---\nname: one\ndescription: {}\n  first\n  # kept\n\n  last\n\n"
        "scope: kit\n---\n".format(header)
    )
    assert fm["description"] == expected
    assert fm["scope"] == "kit"


def test_a_folded_plain_scalar_joins_its_lines():
    """Implements: TC-821"""
    gen = load_script("gen_skills_index")
    fm = gen.parse_frontmatter(
        "---\nname: one\ndescription: Use when\n  folding a\n  long line\nscope: kit\n---\n"
    )
    assert fm["description"] == "Use when folding a long line"
    assert fm["scope"] == "kit"


@pytest.mark.parametrize("field", ["name", "description", "compatibility"])
@pytest.mark.parametrize(
    "value, form",
    [
        ("[one, two]", "a flow collection"),
        ("{a: b}", "a flow collection"),
        ("&anchor one", "an anchor"),
        ("*anchor", "an alias"),
        ("!!str one", "a tag"),
        ("'one", "an unclosed quoted scalar"),
        ('"one" two', "text after a closing quote"),
        ("\n  key: value", "a block collection"),
        ("\n  - item", "a block collection"),
        ("one: two", PLAIN_COLON),
        ("one:", PLAIN_COLON),
        ("one\n  two: three", PLAIN_COLON),
        ("- one", "a plain scalar opening with the indicator '-'"),
        ("? one", "a plain scalar opening with the indicator '?'"),
        ("%one", "a plain scalar opening with the indicator '%'"),
        ("@one", "a plain scalar opening with the indicator '@'"),
        ("`one`", "a plain scalar opening with the indicator '`'"),
        (",one", "a plain scalar opening with the indicator ','"),
        ("\n  %one", "a plain scalar opening with the indicator '%'"),
        ("\n  `one`", "a plain scalar opening with the indicator '`'"),
        ("\n  ? one", "a plain scalar opening with the indicator '?'"),
        ("|\n    one\n  two", BLOCK_STRAY),
        ("|2\n  one\n two", BLOCK_STRAY),
    ],
)
def test_a_validated_field_in_an_unsupported_form_is_refused(
    tmp_path, monkeypatch, capsys, field, value, form
):
    """Implements: TC-821"""
    gen = load_script("gen_skills_index")
    fields = {"name": "one", "description": FLOOR_TEXT}
    fields[field] = value
    front = "---\n" + "".join("{}: {}\n".format(k, v) for k, v in fields.items())
    skills = tmp_path / "skills"
    _skill(skills, "one", front + "---\n")
    code, refused = _check(gen, monkeypatch, capsys, skills)
    assert code == 1
    assert refused == [
        "gen_skills_index: REFUSED - one: {} is written as {}, which the reader "
        "does not support".format(field, form)
    ]


@pytest.mark.parametrize(
    "value, expected",
    [
        ("one:two", "one:two"),
        ("a -b ?c", "a -b ?c"),
        ("-one", "-one"),
        ("?one", "?one"),
        (":one", ":one"),
        ("one # note: here", "one"),
        ('"one: two"', "one: two"),
        ("'- one'", "- one"),
    ],
)
def test_a_plain_or_quoted_value_a_yaml_loader_reads_passes(
    tmp_path, monkeypatch, capsys, value, expected
):
    """Implements: TC-821"""
    gen = load_script("gen_skills_index")
    front = _front(extra="compatibility: {}\n".format(value))
    assert gen.parse_frontmatter(front)["compatibility"] == expected
    skills = tmp_path / "skills"
    _skill(skills, "one", front)
    assert _check(gen, monkeypatch, capsys, skills) == (0, [])


def test_a_comment_line_below_a_block_scalar_ends_it(tmp_path, monkeypatch, capsys):
    """Implements: TC-821"""
    gen = load_script("gen_skills_index")
    front = _front(extra="compatibility: |\n    first\n  # note\n\nscope: kit\n")
    fm = gen.parse_frontmatter(front)
    assert fm["compatibility"] == "first\n"
    assert fm["scope"] == "kit"
    skills = tmp_path / "skills"
    _skill(skills, "one", front)
    assert _check(gen, monkeypatch, capsys, skills) == (0, [])


def test_a_byte_order_mark_before_the_opening_fence_is_skipped(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-821"""
    gen = load_script("gen_skills_index")
    assert gen.parse_frontmatter("\ufeff" + _front())["name"] == "one"
    skills = tmp_path / "skills"
    _skill(skills, "one", "\ufeff" + _front())
    assert _check(gen, monkeypatch, capsys, skills) == (0, [])


def test_other_fields_are_not_validated(tmp_path, monkeypatch, capsys):
    """Implements: TC-821"""
    gen = load_script("gen_skills_index")
    skills = tmp_path / "skills"
    extra = (
        "tags: [a, b]\nmetadata: {author: x}\nlicense: &l MIT\n"
        "allowed-tools: !!str Bash\n"
    )
    _skill(skills, "one", _front(extra=extra))
    assert _check(gen, monkeypatch, capsys, skills) == (0, [])
    assert gen.parse_frontmatter(_front(extra=extra))["tags"] == ["a", "b"]


# --- TC-822: the limits -------------------------------------------------------


@pytest.mark.parametrize(
    "folder, name, case",
    [
        ("one", "", "name is missing or blank"),
        ("a" * 65, "a" * 65, "name is 65 characters, over the 64-character limit"),
        ("One", "One", "name 'One' is not kebab-case"),
        ("one_two", "one_two", "name 'one_two' is not kebab-case"),
        ("-one", "-one", "name '-one' is not kebab-case"),
        ("one-", "one-", "name 'one-' is not kebab-case"),
        ("one--two", "one--two", "name 'one--two' is not kebab-case"),
        ("one", "two", "name 'two' is not its folder 'one'"),
    ],
)
def test_a_name_breaking_a_limit_is_refused(
    tmp_path, monkeypatch, capsys, folder, name, case
):
    """Implements: TC-822"""
    gen = load_script("gen_skills_index")
    skills = tmp_path / "skills"
    _skill(skills, folder, _front(name=name))
    code, refused = _check(gen, monkeypatch, capsys, skills)
    assert code == 1
    assert len(refused) == 1, refused
    assert refused[0].startswith(
        "gen_skills_index: REFUSED - {}: {}".format(folder, case)
    ), refused


@pytest.mark.parametrize("name", ["a", "a1-b2", "x" * 64, "0-9"])
def test_a_name_within_the_limits_passes(tmp_path, monkeypatch, capsys, name):
    """Implements: TC-822"""
    gen = load_script("gen_skills_index")
    skills = tmp_path / "skills"
    _skill(skills, name, _front(name=name))
    assert _check(gen, monkeypatch, capsys, skills) == (0, [])


def test_the_description_ceiling_is_1024_characters(tmp_path, monkeypatch, capsys):
    """Implements: TC-822"""
    gen = load_script("gen_skills_index")
    over = tmp_path / "over" / "skills"
    _skill(over, "one", _front(description="x" * 1025))
    code, refused = _check(gen, monkeypatch, capsys, over)
    assert code == 1
    assert refused == [
        "gen_skills_index: REFUSED - one: description is 1025 characters, over "
        "the 1024-character ceiling"
    ]
    level = tmp_path / "level" / "skills"
    _skill(level, "one", _front(description="x" * 1024))
    assert _check(gen, monkeypatch, capsys, level) == (0, [])


def test_a_length_is_counted_with_its_surrounding_whitespace_removed(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-822"""
    gen = load_script("gen_skills_index")
    skills = tmp_path / "skills"
    front = _front(
        description='"   {}   "'.format("x" * 1024),
        extra='compatibility: "  {}  "\n'.format("c" * 500),
    )
    assert len(gen.parse_frontmatter(front)["description"]) == 1030
    _skill(skills, "one", front)
    assert _check(gen, monkeypatch, capsys, skills) == (0, [])


def test_a_missing_description_is_refused(tmp_path, monkeypatch, capsys):
    """Implements: TC-822"""
    gen = load_script("gen_skills_index")
    skills = tmp_path / "skills"
    _skill(skills, "one", "---\nname: one\n---\n")
    code, refused = _check(gen, monkeypatch, capsys, skills)
    assert code == 1
    assert refused == [
        "gen_skills_index: REFUSED - one: description is missing or blank"
    ]


def test_the_compatibility_ceiling_is_500_characters(tmp_path, monkeypatch, capsys):
    """Implements: TC-822"""
    gen = load_script("gen_skills_index")
    over = tmp_path / "over" / "skills"
    _skill(over, "one", _front(extra="compatibility: {}\n".format("c" * 501)))
    code, refused = _check(gen, monkeypatch, capsys, over)
    assert code == 1
    assert refused == [
        "gen_skills_index: REFUSED - one: compatibility is 501 characters, over "
        "the 500-character ceiling"
    ]
    level = tmp_path / "level" / "skills"
    _skill(level, "one", _front(extra="compatibility: {}\n".format("c" * 500)))
    assert _check(gen, monkeypatch, capsys, level) == (0, [])


def test_every_refusal_is_printed_before_the_floor_and_the_index(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-822"""
    gen = load_script("gen_skills_index")
    skills = tmp_path / "skills"
    _skill(skills, "one", _front(name="two", description="short"))
    _skill(skills, "three", _front(name="three", description="x" * 1025))
    _skill(skills, "four", _front(name="four", description="short"))
    code = _main(gen, monkeypatch, "--skills", skills, "--check")
    err = capsys.readouterr().err
    assert code == 1
    refused = [ln for ln in err.splitlines() if "REFUSED" in ln]
    assert len(refused) == 2, err
    assert "REFUSED - one: name 'two'" in refused[0]
    assert "REFUSED - three: description is 1025" in refused[1]
    assert "SHORT" not in err and "STALE" not in err, err


# --- TC-823: the link check ---------------------------------------------------


def _linked(tmp_path, body):
    skills = tmp_path / "skills"
    _skill(skills, "one", _front(), body)
    (skills / "one" / "ref.md").write_text("ref\n", encoding="utf-8")
    (skills / "one" / "sub").mkdir()
    return skills


def test_a_link_naming_no_file_is_refused(tmp_path, monkeypatch, capsys):
    """Implements: TC-823"""
    gen = load_script("gen_skills_index")
    skills = _linked(tmp_path, "See [gone](missing.md#part) and [ok](ref.md).\n")
    code, refused = _check(gen, monkeypatch, capsys, skills)
    assert code == 1
    assert refused == [
        "gen_skills_index: REFUSED - one: link 'missing.md#part' names no file "
        "from this copy"
    ]


@pytest.mark.parametrize(
    "body",
    [
        "[a](ref.md#section)\n",
        "[a](./ref.md 'title')\n",
        "[a](<ref.md>)\n",
        "![img](ref.md)\n",
        "[a](sub)\n",
        "[a](#in-page)\n",
        "[a](https://example.com/x.md)\n",
        "[a](mailto:someone@example.com)\n",
        "[a](/absolute/path.md)\n",
        "`[a](missing.md)` in a code span\n",
        "```\n[a](missing.md)\n```\n",
        "~~~md\n[a](missing.md)\n~~~\n",
        "````\n```\n[a](missing.md)\n````\n",
        "```\n```python\n[a](missing.md)\n```\n",
        "`a span\n[a](missing.md) over a line break`\n",
        "[^1]: a footnote, not a link\n",
    ],
)
def test_links_that_resolve_or_are_not_checked_pass(
    tmp_path, monkeypatch, capsys, body
):
    """Implements: TC-823"""
    gen = load_script("gen_skills_index")
    skills = _linked(tmp_path, body)
    assert _check(gen, monkeypatch, capsys, skills) == (0, [])


@pytest.mark.parametrize(
    "body",
    [
        "![img](missing.png)\n",
        "[ref]: missing.md\n",
        "[a](sub/missing.md)\n",
        "```\ncode\n````\n[a](missing.md)\n",
        "`a\n\n[a](missing.md)\n\nb`\n",
        "`a\n```\ncode\n```\n[a](missing.md) b`\n",
    ],
)
def test_images_and_reference_definitions_are_checked(
    tmp_path, monkeypatch, capsys, body
):
    """Implements: TC-823"""
    gen = load_script("gen_skills_index")
    skills = _linked(tmp_path, body)
    code, refused = _check(gen, monkeypatch, capsys, skills)
    assert code == 1 and len(refused) == 1, refused


def _fanout(tmp_path, link):
    """A source skill linking `link`, beside a doc the source resolves, and a
    byte-identical `.claude` copy under the root."""
    root = tmp_path / "repo"
    source = root / "kit" / "skills"
    skill = _skill(source, "one", _front(), "See [doc]({}).\n".format(link))
    (root / "kit" / "DOC.md").write_text("doc\n", encoding="utf-8")
    copy = root / ".claude" / "skills" / "one"
    copy.mkdir(parents=True)
    (copy / "SKILL.md").write_bytes(skill.read_bytes())
    return root, source


def test_a_copy_whose_link_names_no_file_fails_the_fanout_check(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-823"""
    gen = load_script("gen_skills_index")
    root, source = _fanout(tmp_path, "../../DOC.md")
    code = _main(gen, monkeypatch, "--check-agents", "--source", source, "--root", root)
    err = capsys.readouterr().err
    assert code == 1
    links = [ln for ln in err.splitlines() if "LINK" in ln]
    assert links == [
        "gen_skills_index: LINK - .claude/skills/one/SKILL.md: link '../../DOC.md' "
        "names no file from this copy"
    ], err
    assert "drifted" not in err


def test_a_copy_whose_link_resolves_passes_the_fanout_check(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-823"""
    gen = load_script("gen_skills_index")
    root, source = _fanout(tmp_path, "../../../kit/DOC.md")
    code = _main(gen, monkeypatch, "--check-agents", "--source", source, "--root", root)
    assert code == 0, capsys.readouterr().err


def test_an_orphan_copy_is_not_link_checked(tmp_path, monkeypatch, capsys):
    """Implements: TC-823"""
    gen = load_script("gen_skills_index")
    root, source = _fanout(tmp_path, "../../../kit/DOC.md")
    orphan = root / ".claude" / "skills" / "gone"
    _skill(orphan.parent, "gone", _front(name="gone"), "[x](missing.md)\n")
    code = _main(gen, monkeypatch, "--check-agents", "--source", source, "--root", root)
    err = capsys.readouterr().err
    assert code == 0, err
    assert "orphan" in err and "LINK" not in err


def test_this_trees_skills_pass_both_checks(monkeypatch, capsys):
    """Implements: TC-823"""
    gen = load_script("gen_skills_index")
    assert _main(gen, monkeypatch, "--skills", SKILLS, "--check") == 0
    monkeypatch.chdir(ROOT)
    assert _main(gen, monkeypatch, "--check-agents", "--root", ROOT) == 0
    out = capsys.readouterr()
    assert "REFUSED" not in out.err and "LINK" not in out.err


def test_the_antidote_link_resolves_from_every_copy():
    """Implements: TC-823"""
    gen = load_script("gen_skills_index")
    copies = [SKILLS / "antidote" / "SKILL.md"] + [
        ROOT / d / "antidote" / "SKILL.md"
        for d in gen.AGENT_SKILLS_DIRS
        if (ROOT / d / "antidote").is_dir()
    ]
    assert len(copies) >= 3, copies
    for copy in copies:
        text = copy.read_text(encoding="utf-8")
        assert "PROCESS.md" in text
        assert gen.link_problems(copy, text) == [], copy
