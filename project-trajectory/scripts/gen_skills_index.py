#!/usr/bin/env python3
"""Generate the skills applicability index from the SKILL.md frontmatter.

Stack-agnostic kit, stdlib-only (Python 3.11+). The kit's `skills/` folder holds
agent-neutral skill definitions (one dir per skill, each with a `SKILL.md` whose
YAML-ish frontmatter carries the agent-facing `name`/`description` and this kit's
applicability metadata: `stacks`, `domains`, `phases`, `tags`, `scope`). This
script scans them and writes a flat `skills/INDEX.csv` — one row per skill — so a
human or tool can read applicability cheaply without opening every SKILL.md (the
same "generated, don't hand-maintain" stance as the registries and the code map).

`SKILL.md` frontmatter is a `---` block opened on the first line and closed by a
second `---` line, holding `key: value` entries. The reader (`read_frontmatter`,
no external YAML dependency, per the stdlib-only rule) supports plain, quoted and
`|`/`>` block scalars with ` #` comments, and one-line `[a, b, c]` lists for the
applicability fields. The three fields an agent's loader validates (`name`,
`description`, `compatibility`) written in any other form are refused under
`--check` rather than guessed (WI-1155, LLR-701).

Usage:
    python scripts/gen_skills_index.py [--skills skills] [--check]

    --check   Exit nonzero if a skill breaks a frontmatter limit or holds a
              relative link naming no file (REFUSED lines, LLR-701 to LLR-703),
              if a description is under DESCRIPTION_FLOOR characters, or if
              INDEX.csv is stale, like `gen_arch_map.py --check`. Use in CI / a
              gate.
    default   (Re)write skills/INDEX.csv from the SKILL.md files.

Component: CMP-009

Contracts: IF-019, IF-254 — the interface seams this module declares (process.md §8; rows of record in docs/requirements/interfaces.toml).

Contract IF-019: the skills index, comma-separated, UTF-8 with LF line ends: a
    one-line generated banner comment, a header row, then one row per skill
    under the columns name, scope, stacks, domains, phases, tags, description,
    list values joined by spaces

Contract IF-254: 0 no skill is refused, every description is at or over the
    floor and the index is fresh, or there is no skills directory · 1 a skill
    refused for its frontmatter, a stated limit or a link naming no file, a
    description under the floor, or a stale index, under the check

IF-019 is `skills/INDEX.csv`, under the fixed `COLUMNS`; this module is its
sole writer. The floor is `DESCRIPTION_FLOOR`. What the check does when is
LLR-281's and LLR-025's; the frontmatter reader and its refusals are LLR-701's,
the limits LLR-702's and the link check, on the source and on each per-agent
copy, LLR-703's.
"""

import argparse
import csv
import io
import re
import sys
from pathlib import Path
from urllib.parse import unquote

# The console guard's one home is the shipped package (WI-448 / D-8);
# aliased to the module-local name so no call site changes.
from kitlib.config import utf8_console as _utf8_console

# Column order of the generated index. `scope` and the applicability axes come
# first so a scan can filter on them without reading `description`.
COLUMNS = ["name", "scope", "stacks", "domains", "phases", "tags", "description"]
LIST_FIELDS = ("stacks", "domains", "phases", "tags")


# The per-agent skill dirs the kit fans the neutral source out to (S7). Mirrors
# the `skills_dir` values in bootstrap.AGENTS — kept a small duplicated constant
# (gen_skills_index must not import bootstrap; both stay single stdlib files, the
# F5 rule). `.agents/` is Codex's AGENTS.md-mirror location.
AGENT_SKILLS_DIRS = (".claude/skills", ".gemini/skills", ".agents/skills")


def _skill_files(skill_dir):
    """Sorted POSIX-relative paths of every file under a skill dir."""
    return sorted(
        p.relative_to(skill_dir).as_posix() for p in skill_dir.rglob("*") if p.is_file()
    )


def check_agent_sync(source, root):
    """Verify every per-agent skill copy under `root` is byte-identical to its
    neutral `source` skill (S7 checked fan-out). Returns (drifts, orphans,
    checked): `drifts` a list of hard-failing drift descriptions, `orphans` a
    list of non-failing warnings (a per-agent copy whose skill no longer exists
    in source), `checked` the number of per-agent skills compared.

    Vacuous (empty) when `source` is absent or no per-agent skills dir exists.
    Only skills that EXIST in a per-agent dir are compared — a subset dir is
    legitimate (a scope-matched downstream materializes only some skills), so a
    source skill MISSING from a per-agent dir is NOT reported. Byte comparison
    reads bytes (a CRLF vs LF difference must neither false-drift nor false-pass;
    the tracked copies are byte-identical as committed).

    Implements: SR-112, LLR-043
    """
    drifts, orphans, checked = [], [], 0
    if not source.is_dir():
        return drifts, orphans, checked
    for rel_dir in AGENT_SKILLS_DIRS:
        agent_skills = root / rel_dir
        if not agent_skills.is_dir():
            continue
        for name_dir in sorted(p for p in agent_skills.iterdir() if p.is_dir()):
            src_skill = source / name_dir.name
            if not (src_skill / "SKILL.md").exists():
                # A copy with no source can't be verified or fixed by --sync;
                # surface it (a removed skill left behind) but don't hard-fail —
                # the fix is a manual removal, not a re-materialize.
                orphans.append("{}/{}: no source skill".format(rel_dir, name_dir.name))
                continue
            checked += 1
            src_files, dst_files = _skill_files(src_skill), _skill_files(name_dir)
            if src_files != dst_files:
                drifts.append(
                    "{}/{}: file set differs from source (source={}, copy={})".format(
                        rel_dir, name_dir.name, src_files, dst_files
                    )
                )
                continue
            for rel in src_files:
                if (src_skill / rel).read_bytes() != (name_dir / rel).read_bytes():
                    drifts.append(
                        "{}/{}/{}: bytes differ from source".format(
                            rel_dir, name_dir.name, rel
                        )
                    )
    return drifts, orphans, checked


# The fields an agent's skill loader validates (agentskills.io). The reader
# refuses any of them written in a form it does not support, rather than guess
# a value an agent's YAML parser could read differently; the other fields are
# this kit's applicability metadata and are not validated (WI-1155 S7).
# Implements: LLR-701
VALIDATED_FIELDS = ("name", "description", "compatibility")

# A key line: a column-0 key, its colon, then a space or the line's end.
KEY_RE = re.compile(r"([A-Za-z_][\w.-]*):(?:[ \t]+(.*))?\Z")
# A block scalar's header: `|` or `>`, an optional indentation digit and an
# optional chomping mark in either order, then an optional comment.
BLOCK_RE = re.compile(r"([|>])(?:([1-9])?([+-])?|([+-])([1-9]))[ \t]*(?:#.*)?\Z")
SINGLE_RE = re.compile(r"'((?:[^']|'')*)'(.*)\Z", re.DOTALL)
DOUBLE_RE = re.compile(r'"((?:[^"\\]|\\.)*)"(.*)\Z', re.DOTALL)
ESCAPES = {"n": "\n", "t": "\t", "r": "\r", "0": "\0"}
# The first character of a value in a form the reader does not support.
UNSUPPORTED_MARKS = {
    "[": "a flow collection",
    "{": "a flow collection",
    "&": "an anchor",
    "*": "an alias",
    "!": "a tag",
}
# A plain scalar a YAML loader refuses: one opening with an indicator it has no
# other reading for (`-` and `?` only before a space or the end), or holding a
# colon before a space or its line's end, which reads as a mapping.
RESERVED_RE = re.compile(r"[,\]}%@`]|[-?](?:[ \t]|\Z)")
PLAIN_COLON_RE = re.compile(r":(?:[ \t]|\Z)")


def _fence_block(text):
    """`(block, problem)`: the frontmatter's lines between its two `---` fences,
    or `(None, problem)` naming the structural case that leaves it unread."""
    lines = text.lstrip("﻿").splitlines()
    if not lines or lines[0].rstrip() != "---":
        return None, "frontmatter not opened: the first line is not '---'"
    for end in range(1, len(lines)):
        if lines[end].rstrip() == "---":
            return lines[1:end], None
    return None, "frontmatter not closed: no '---' line ends the block"


def _entries(block):
    """Each entry as `(key, first, rest)`: `first` the text after the colon,
    `rest` the indented and blank lines below it. A column-0 comment line ends
    an entry, and a column-0 line that is no key is skipped."""
    entries, current = [], None
    for line in block:
        m = KEY_RE.match(line)
        if m:
            current = (m.group(1), (m.group(2) or "").strip(), [])
            entries.append(current)
        elif current is not None and (not line.strip() or line[0] in " \t"):
            current[2].append(line)
        else:
            current = None
    return entries


def _cut_comment(text):
    """`(text, cut)`: a plain scalar line's text before a ` #` comment, and
    whether a comment cut it."""
    if text.startswith("#"):
        return "", True
    m = re.search(r"[ \t]#", text)
    if m:
        return text[: m.start()].rstrip(), True
    return text, False


def _fold(parts):
    """Join a scalar's lines as YAML folds them: the break between two lines
    becomes a space, each blank line a line break, and a more-indented line
    keeps the breaks around it."""
    out, prev = "", None
    for part in parts:
        if not part:
            out += "\n"
        elif prev is None:
            out += part
        elif prev and not prev[0].isspace() and not part[0].isspace():
            out += " " + part
        elif prev:
            out += "\n" + part
        else:
            out += part
        prev = part
    return out


def _plain_form(parts):
    """The form a YAML loader refuses in a plain scalar's lines, or None."""
    head = next((part for part in parts if part), "")
    if RESERVED_RE.match(head):
        return "a plain scalar opening with the indicator '{}'".format(head[0])
    if any(PLAIN_COLON_RE.search(part) for part in parts):
        return "a plain scalar with a colon before a space or its line's end"
    return None


def _plain(first, rest):
    """`(value, form)` for a plain scalar: its first line and each continuation
    line, folded, up to a comment that follows text. A value that is only a
    comment reads empty; one a YAML loader refuses is named by its form."""
    parts = []
    for line in [first] + [r.strip() for r in rest]:
        text, cut = _cut_comment(line)
        parts.append(text)
        if cut and any(parts):
            break
    form = _plain_form(parts)
    return (None, form) if form else (_fold(parts).strip(), None)


def _unescape(m):
    """A double-quoted scalar's escape: a named one, or the escaped character."""
    return ESCAPES.get(m.group(1), m.group(1))


def _quoted(first, rest):
    """`(value, form)` for a single- or double-quoted scalar, its lines folded;
    a missing closing quote, or text after it that is no comment, is a form
    the reader does not support."""
    text = _fold([first] + [r.strip() for r in rest])
    m = (SINGLE_RE if first[0] == "'" else DOUBLE_RE).match(text)
    if not m:
        return None, "an unclosed quoted scalar"
    if m.group(2).strip() and not re.match(r"\s+#", m.group(2)):
        return None, "text after a closing quote"
    if first[0] == "'":
        return m.group(1).replace("''", "'"), None
    return re.sub(r"\\(.)", _unescape, m.group(1), flags=re.DOTALL), None


def _block_lines(rest, indent):
    """`(lines, stray)`: a block scalar's content lines, de-indented by the
    header's digit or, with none, by the first content line's own indentation.
    A line indented less ends the content; `stray` is whether any line other
    than a blank or a comment follows it, which YAML refuses."""
    if not indent:
        depths = [len(r) - len(r.lstrip(" ")) for r in rest if r.strip()]
        indent = depths[0] if depths else 0
    out = []
    for i, line in enumerate(rest):
        if not line.strip():
            out.append("")
        elif len(line) - len(line.lstrip(" ")) < indent:
            tail = (r.strip() for r in rest[i:])
            return out, any(r and not r.startswith("#") for r in tail)
        else:
            out.append(line[indent:])
    return out, False


def _chomp(text, mark, trailing):
    """Apply a block scalar's chomping: strip (`-`) drops the final line break,
    keep (`+`) keeps it and each trailing blank line, clip keeps one break."""
    if mark == "-":
        return text
    if mark == "+":
        return text + "\n" * (trailing + (1 if text else 0))
    return text + "\n" if text else ""


def _block(header, rest):
    """`(value, form)` for a `|` (literal) or `>` (folded) block scalar, where a
    `#` line is content."""
    m = BLOCK_RE.match(header)
    if not m:
        return None, "a block scalar with an unsupported header"
    lines, stray = _block_lines(rest, int(m.group(2) or m.group(5) or 0))
    if stray:
        return None, "a block scalar with a line indented less than its content"
    body = list(lines)
    while body and not body[-1]:
        body.pop()
    text = "\n".join(body) if m.group(1) == "|" else _fold(body)
    return _chomp(text, m.group(3) or m.group(4) or "", len(lines) - len(body)), None


def _nested(first, rest):
    """Whether an empty value opens an indented mapping or sequence below it."""
    if first and not first.startswith("#"):
        return False
    for line in (r.strip() for r in rest):
        if line and not line.startswith("#"):
            return bool(KEY_RE.match(line) or line == "-" or line.startswith("- "))
    return False


def _scalar(first, rest):
    """`(value, None)` for a supported scalar, `(None, form)` naming the form
    the reader does not support."""
    if first[:1] in ("|", ">"):
        return _block(first, rest)
    if first[:1] in UNSUPPORTED_MARKS:
        return None, UNSUPPORTED_MARKS[first[0]]
    if _nested(first, rest):
        return None, "a block collection"
    if first[:1] in ("'", '"'):
        return _quoted(first, rest)
    return _plain(first, rest)


def _unvalidated(first):
    """An unvalidated field the scalar reader cannot read keeps its reading from
    before the reader: a one-line `[a, b]` list, or else its text."""
    if first.startswith("[") and first.endswith("]"):
        return [v.strip() for v in first[1:-1].split(",") if v.strip()]
    return first


def read_frontmatter(text):
    """`(fields, problems)` for a SKILL.md's text.

    `fields` maps each key to its value: a string, a list for an unvalidated
    one-line `[a, b]`, or None for a validated field written in a form the
    reader does not support, which `problems` then names. A block that is not
    opened on the first line, or not closed, gives `(None, [its case])`.

    Implements: LLR-701
    """
    block, problem = _fence_block(text)
    if block is None:
        return None, [problem]
    fields, problems = {}, []
    for key, first, rest in _entries(block):
        value, form = _scalar(first, rest)
        if form and key in VALIDATED_FIELDS:
            problems.append(
                "{} is written as {}, which the reader does not support".format(
                    key, form
                )
            )
        fields[key] = (
            _unvalidated(first) if form and key not in VALIDATED_FIELDS else value
        )
    return fields, problems


def parse_frontmatter(text):
    """The leading frontmatter as a dict (`read_frontmatter`'s fields, a field
    it refused left out); {} when there is no readable block.

    Implements: LLR-025
    """
    fields, _ = read_frontmatter(text)
    return {k: v for k, v in (fields or {}).items() if v is not None}


# The agentskills.io limits a skill must meet to load in every agent.
# Implements: LLR-702
NAME_LIMIT = 64
DESCRIPTION_CEILING = 1024
COMPATIBILITY_CEILING = 500
NAME_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")


def _name_problems(name, folder):
    """Each limit a `name` breaks: blank, over the limit, not kebab-case, or
    not its folder."""
    if not name.strip():
        return ["name is missing or blank"]
    out = []
    if len(name) > NAME_LIMIT:
        out.append(
            "name is {} characters, over the {}-character limit".format(
                len(name), NAME_LIMIT
            )
        )
    if not NAME_RE.match(name):
        out.append(
            "name '{}' is not kebab-case: lowercase letters, digits and single "
            "hyphens, none leading or trailing".format(name)
        )
    if name != folder:
        out.append("name '{}' is not its folder '{}'".format(name, folder))
    return out


def _ceiling(field, value, ceiling):
    """A field's length over its ceiling, in characters, its ends trimmed."""
    length = len(value.strip())
    if length > ceiling:
        return [
            "{} is {} characters, over the {}-character ceiling".format(
                field, length, ceiling
            )
        ]
    return []


def limit_problems(fields, folder):
    """Each stated limit the frontmatter `fields` break, for a skill in `folder`.
    A field already refused for its form (None) is not judged again.

    Implements: LLR-702
    """
    name, description, compatibility = (fields.get(k, "") for k in VALIDATED_FIELDS)
    out = [] if name is None else _name_problems(name, folder)
    if description is not None and not description.strip():
        out.append("description is missing or blank")
    elif description is not None:
        out += _ceiling("description", description, DESCRIPTION_CEILING)
    if compatibility is not None:
        out += _ceiling("compatibility", compatibility, COMPATIBILITY_CEILING)
    return out


# Markdown link syntax the link check reads, outside code.
# Implements: LLR-703
FENCE_RE = re.compile(r" {0,3}(`{3,}|~{3,})(.*)\Z")
# A code span closes within its paragraph: its text crosses no blank line.
CODE_SPAN_RE = re.compile(
    r"(?<!`)(`+)(?!`)(?:(?!\n[ \t]*\n).)*?(?<!`)\1(?!`)", re.DOTALL
)
INLINE_LINK_RE = re.compile(r"\]\(\s*(<[^>\n]*>|[^\s)]+)")
REFERENCE_RE = re.compile(r"^ {0,3}\[(?!\^)[^\]\n]+\]:[ \t]*(<[^>\n]*>|\S+)", re.M)
SCHEME_RE = re.compile(r"[A-Za-z][A-Za-z0-9+.-]*:")


def _closes(m, fence):
    """Whether a fence line `m` closes the open `fence`: the same character, at
    least as long, and nothing after it but spaces."""
    return bool(
        m
        and m.group(1)[0] == fence[0]
        and len(m.group(1)) >= len(fence)
        and not m.group(2).strip()
    )


def _prose(text):
    """The text outside fenced code blocks and inline code spans, where link
    syntax is not a link; a fenced block's lines read as blank, so it ends the
    paragraph a code span must close in."""
    kept, fence = [], None
    for line in text.splitlines():
        m = FENCE_RE.match(line)
        if fence is None and m:
            fence = m.group(1)
        elif fence is not None and _closes(m, fence):
            fence = None
        elif fence is None:
            kept.append(line)
            continue
        kept.append("")
    return CODE_SPAN_RE.sub(" ", "\n".join(kept))


def relative_targets(text):
    """Each inline link, image and reference-definition target that is
    relative: not absolute, not a `scheme:` address, not a bare `#anchor`."""
    prose = _prose(text)
    for target in INLINE_LINK_RE.findall(prose) + REFERENCE_RE.findall(prose):
        target = target.strip("<>")
        if target and not target.startswith(("#", "/")) and not SCHEME_RE.match(target):
            yield target


def link_problems(skill_md, text=None):
    """Each relative link in `skill_md` that names no file from that copy's own
    location, its `#fragment` stripped and its percent-escapes decoded.

    Implements: LLR-703
    """
    text = skill_md.read_text(encoding="utf-8") if text is None else text
    out = []
    for target in relative_targets(text):
        path = unquote(target.split("#", 1)[0])
        if path and not (skill_md.parent / path).exists():
            out.append("link '{}' names no file from this copy".format(target))
    return out


def skill_problems(skill_md):
    """Every refusal one source SKILL.md draws: its frontmatter's structure and
    forms, the limits, and its links.

    Implements: LLR-701, LLR-702, LLR-703
    """
    text = skill_md.read_text(encoding="utf-8")
    fields, problems = read_frontmatter(text)
    if fields is not None:
        problems += limit_problems(fields, skill_md.parent.name)
    return problems + link_problems(skill_md, text)


def refuse_skill_problems(skills_dir):
    """`--check`'s first refusal: one REFUSED line per case, naming the skill's
    folder and the case, then exit 1, before the floor and the index.

    Implements: SR-224, LLR-702
    """
    found = [
        (skill_md.parent.name, case)
        for skill_md in sorted(skills_dir.glob("*/SKILL.md"))
        for case in skill_problems(skill_md)
    ]
    for name, case in found:
        print("gen_skills_index: REFUSED - {}: {}".format(name, case), file=sys.stderr)
    if found:
        sys.exit(1)


def copy_link_problems(source, root):
    """Each relative link of a per-agent copy under `root` that names no file
    from that copy, as `<agent dir>/<skill>/SKILL.md: <case>`. An orphan copy
    (no source skill) is not judged: it is a warning already.

    Implements: SR-112, LLR-703
    """
    found = []
    for rel_dir in AGENT_SKILLS_DIRS:
        for copy_md in sorted((root / rel_dir).glob("*/SKILL.md")):
            if (source / copy_md.parent.name / "SKILL.md").exists():
                found += [
                    "{}/{}/SKILL.md: {}".format(rel_dir, copy_md.parent.name, case)
                    for case in link_problems(copy_md)
                ]
    return found


def refuse_copy_links(source, root):
    """`--check-agents`' link refusal: one LINK line per broken link, then exit 1.

    Implements: SR-112, LLR-703
    """
    broken = copy_link_problems(source, root)
    for case in broken:
        print("gen_skills_index: LINK - {}".format(case), file=sys.stderr)
    if broken:
        print(
            "  fix the link in the source skill so it names a file from every "
            "copy, then run `python project-trajectory/scripts/bootstrap.py "
            "--dest . --sync`.",
            file=sys.stderr,
        )
        sys.exit(1)


def load_skills(skills_dir, check):
    """The rows `collect_skills` returns; under the check, every refusal is
    printed and the run exits 1 first.

    Implements: LLR-702
    """
    if check:
        refuse_skill_problems(skills_dir)
    return collect_skills(skills_dir)


def collect_skills(skills_dir):
    """Return the parsed frontmatter of every `<skill>/SKILL.md`, sorted by name.

    Each entry is a dict with the COLUMNS keys; list fields are rendered as
    space-joined strings for the flat CSV. A SKILL.md missing `name`/`description`
    is a hard error (the two agent-required fields)."""
    rows = []
    for skill_md in sorted(skills_dir.glob("*/SKILL.md")):
        fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        name = fm.get("name", "").strip()
        if not name:
            raise ValueError(
                "{}: missing required 'name' in frontmatter".format(skill_md)
            )
        if name != skill_md.parent.name:
            raise ValueError(
                "{}: name '{}' != directory '{}'".format(
                    skill_md, name, skill_md.parent.name
                )
            )
        if not fm.get("description", "").strip():
            raise ValueError("{}: missing required 'description'".format(skill_md))
        row = {"name": name}
        row["scope"] = (fm.get("scope") or "kit").strip()
        for f in LIST_FIELDS:
            val = fm.get(f, [])
            if isinstance(val, str):
                val = [val] if val else []
            row[f] = " ".join(val) if val else "any" if f != "tags" else ""
        row["description"] = fm.get("description", "").strip()
        rows.append(row)
    return rows


# The leading comment row every emitted INDEX.csv carries — the ruled
# generated-but-LIVE form (OI-56 (a), WI-505): a plain `#`-prefixed line, since
# no consumer of this file parses it with `csv.reader`/`DictReader` (each reads
# the SKILL.md frontmatter directly and regenerates; the row-count/applicability
# consumers only check the file's existence or byte-compare it whole), so a
# non-data first line cannot desync a column reader that does not exist.
GENERATED_BANNER = (
    "# GENERATED by scripts/gen_skills_index.py — do not hand-edit; cite the "
    "SKILL.md frontmatter, not this rendering; regenerate: python "
    "scripts/gen_skills_index.py\n"
)


# The shortest `description` --check accepts, in characters. The description is
# the only text an agent reads before deciding to load a skill, so it must say
# WHEN to use it as well as what it does ("Use when <trigger> — <what>"); one
# shorter than this cannot, and a skill that never triggers is dead weight.
# Implements: SR-224, LLR-281
DESCRIPTION_FLOOR = 100


def short_descriptions(rows):
    """The `(name, length)` of every row whose description is under the floor.

    Implements: SR-224, LLR-281
    """
    return [
        (row["name"], len(row["description"]))
        for row in rows
        if len(row["description"]) < DESCRIPTION_FLOOR
    ]


def refuse_short_descriptions(rows):
    """`--check`'s floor: name each description under it and exit 1.

    Implements: SR-224, LLR-281
    """
    short = short_descriptions(rows)
    for name, length in short:
        print(
            "gen_skills_index: SHORT - {}: description is {} characters, under "
            "the {}-character floor; say when to use the skill.".format(
                name, length, DESCRIPTION_FLOOR
            ),
            file=sys.stderr,
        )
    if short:
        sys.exit(1)


def render_index(rows):
    """Render the rows as CSV text (LF-terminated, stable column order), led by
    `GENERATED_BANNER`."""
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow(row)
    return GENERATED_BANNER + buf.getvalue()


# Implements: SR-112, LLR-025
def main():
    _utf8_console()
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--skills", default="skills", help="skills dir (default: skills)")
    ap.add_argument(
        "--check",
        action="store_true",
        help="exit nonzero if INDEX.csv is stale (for CI/gates)",
    )
    ap.add_argument(
        "--check-agents",
        action="store_true",
        help="S7 drift gate: exit nonzero if any per-agent skill copy "
        "(.claude/.gemini/.agents) has drifted from the neutral source. Vacuous "
        "when there is no source or no per-agent dir; fix drift with "
        "`bootstrap.py --sync`. Wired into the pre-commit floor + DevStg-Impl like "
        "gen_arch_map --check.",
    )
    ap.add_argument(
        "--source",
        default=None,
        help="neutral skills source for --check-agents (default: the kit's "
        "skills/ beside this script, e.g. project-trajectory/skills)",
    )
    ap.add_argument(
        "--root",
        default=".",
        help="repo root scanned for per-agent skill dirs by --check-agents "
        "(default: the current directory)",
    )
    args = ap.parse_args()

    if args.check_agents:
        source = (
            Path(args.source)
            if args.source
            else Path(__file__).resolve().parent.parent / "skills"
        )
        drifts, orphans, checked = check_agent_sync(source, Path(args.root))
        for o in orphans:
            print("gen_skills_index: WARN orphan copy - {}".format(o), file=sys.stderr)
        if drifts:
            print(
                "gen_skills_index: STALE - per-agent skill copy(ies) drifted from "
                "{}:".format(source),
                file=sys.stderr,
            )
            for d in drifts:
                print("  - {}".format(d), file=sys.stderr)
            print(
                "  run `python project-trajectory/scripts/bootstrap.py "
                "--dest . --sync` to refresh the copies from source.",
                file=sys.stderr,
            )
            sys.exit(1)
        refuse_copy_links(source, Path(args.root))
        print(
            "gen_skills_index: OK - {} per-agent skill copy(ies) match source.".format(
                checked
            )
        )
        return

    skills_dir = Path(args.skills)
    if not skills_dir.is_dir():
        print("gen_skills_index: no skills dir at {}".format(skills_dir))
        return
    rows = load_skills(skills_dir, args.check)
    index_path = skills_dir / "INDEX.csv"
    new_text = render_index(rows)

    if args.check:
        refuse_short_descriptions(rows)
        # Read as bytes and normalize newlines so the freshness check is stable
        # across platforms (a Windows checkout may hold CRLF; the generated text
        # is LF) — the row *content*, not the line ending, is what must match.
        old = (
            index_path.read_bytes().decode("utf-8").replace("\r\n", "\n")
            if index_path.exists()
            else ""
        )
        if old != new_text:
            print(
                "gen_skills_index: STALE - {} does not match the SKILL.md files; "
                "run `python scripts/gen_skills_index.py`.".format(index_path),
                file=sys.stderr,
            )
            sys.exit(1)
        print("gen_skills_index: OK - {} skill(s), index fresh.".format(len(rows)))
        return

    # Write bytes so the file is LF on every platform (write_text would translate
    # to CRLF on Windows), keeping the committed index stable and diff-free.
    index_path.write_bytes(new_text.encode("utf-8"))
    print("gen_skills_index: wrote {} ({} skill(s)).".format(index_path, len(rows)))


if __name__ == "__main__":
    main()
