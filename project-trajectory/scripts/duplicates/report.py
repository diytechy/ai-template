"""The duplicate finder's renderings (WI-1152): text, JSON and Markdown, for
the findings report and for the code map, and the census's reading.

A finding is advisory: every line of it is a WARN, never a failure label,
and the command exits 0 whatever it reports. Findings whose members are all
tests are tagged `[test]` and come last.

Implements: SR-182, LLR-716, LLR-195

Component: CMP-007
"""

import json

NAME = "check_duplicates"


def ordered(findings):
    """Non-test findings first, then by mode and members."""
    rank = {"identical": 0, "similar": 1, "behavior": 2, "rule": 3, "redefinition": 4}
    return sorted(
        findings,
        key=lambda f: (f.test, rank.get(f.mode, 9), f.members, f.line or 0),
    )


def _describe(finding):
    tag = "[test] " if finding.test else ""
    if finding.mode == "rule":
        where = finding.members[0]
        if finding.line is not None:
            where = "{}:{}".format(where, finding.line)
        head = "rule {} ({})".format(finding.rule, finding.concern)
        text = "{}{}: {}".format(tag, head, where)
    else:
        head = finding.mode
        if finding.mode in ("similar", "behavior"):
            head += " {:.2f}".format(finding.score)
        text = "{}{}: {}".format(tag, head, ", ".join(finding.members))
    return text + (" ({})".format(finding.note) if finding.note else "")


def _trailer_text(result):
    """The lines after the findings or the code map: problems, stale
    entries, notices and absent inputs."""
    lines = ["WARN - " + p for p in result["problems"]]
    lines += ["WARN - stale reviewed entry: " + s for s in result.get("stale", [])]
    lines += ["NOTICE - " + n for n in result["notices"]]
    return lines + ["{}: {}".format(NAME, a) for a in result["absent"]]


def _text(result):
    findings = ordered(result["findings"])
    lines = ["{}: {} finding(s)".format(NAME, len(findings))]
    lines += ["WARN - " + _describe(f) for f in findings]
    return "\n".join(lines + _trailer_text(result))


def _json(result):
    payload = dict(result)
    payload["findings"] = [f.as_dict() for f in ordered(result["findings"])]
    return json.dumps(payload, indent=2, ensure_ascii=False)


def _cell(text):
    return str(text).replace("|", "\\|")


def _md(result):
    findings = ordered(result["findings"])
    lines = ["# Duplicate findings", "", "{} finding(s).".format(len(findings)), ""]
    if findings:
        lines += ["| Mode | Members | Note |", "|---|---|---|"]
        for f in findings:
            mode = f.mode if f.mode != "rule" else "rule " + f.rule
            mode = ("[test] " if f.test else "") + mode
            where = ", ".join(f.members) + (":{}".format(f.line) if f.line else "")
            lines.append(
                "| {} | {} | {} |".format(_cell(mode), _cell(where), _cell(f.note))
            )
    return "\n".join(lines + _trailer_md(result))


def _trailer_md(result):
    """The Markdown sections after the findings or the code map."""
    lines = []
    for title, key in (
        ("Problems", "problems"),
        ("Stale entries", "stale"),
        ("Notices", "notices"),
        ("Absent inputs", "absent"),
    ):
        if result.get(key):
            lines += ["", "## " + title, ""] + ["- " + _cell(x) for x in result[key]]
    return lines


RENDER = {"text": _text, "json": _json, "md": _md}


def render(result, fmt):
    return RENDER[fmt](result)


# --- the code map -------------------------------------------------------------


def _map_text(rows, extra):
    lines = ["{}: code map, {} concern(s)".format(NAME, len(rows))]
    for row in rows:
        lines.append(
            "{}  {}  owner: {}  allowed: {}  {} open".format(
                row["id"],
                row["concern"],
                ", ".join(row["owner"]) or "-",
                ", ".join(row["allowed"]) or "-",
                row["open"],
            )
        )
    return "\n".join(lines + _trailer_text(extra))


def _map_md(rows, extra):
    lines = [
        "# Code map",
        "",
        "| Rule | Concern | Owner | Allowed | Open |",
        "|---|---|---|---|---|",
    ]
    for row in rows:
        cells = (
            row["id"],
            row["concern"],
            ", ".join(row["owner"]),
            ", ".join(row["allowed"]),
            row["open"],
        )
        lines.append("| " + " | ".join(_cell(c) for c in cells) + " |")
    return "\n".join(lines + _trailer_md(extra))


def render_map(rows, extra, fmt):
    """The code map; `extra` carries the problems, notices and absent inputs
    the findings report would name, and every format names them."""
    if fmt == "json":
        return json.dumps(dict(extra, code_map=rows), indent=2, ensure_ascii=False)
    return (_map_md if fmt == "md" else _map_text)(rows, extra)


# --- the census ---------------------------------------------------------------


def census_reading(classes):
    """`(groups, copies, lines)` of the identical classes: each class's
    members after the first (in path and line order) are its redundant
    copies, and their `def`-to-end line spans its redundant lines."""
    groups = copies = lines = 0
    for members in classes:
        ordered_units = sorted(members, key=lambda u: (u.path, u.line))
        groups += 1
        copies += len(ordered_units) - 1
        lines += sum(u.end_line - u.line + 1 for u in ordered_units[1:])
    return groups, copies, lines


def census_lines(reading, baseline):
    """`(stdout lines, stderr lines)` comparing a reading with the stamp."""
    groups, copies, lines = reading
    measured = "{} group(s) / {} redundant copy/copies / {} redundant line(s)".format(
        groups, copies, lines
    )
    if baseline is None:
        return [
            "{}: {} — no baseline stamped (docs/stack.ini [dupes-census])".format(
                NAME, measured
            )
        ], []
    stamped = "{} / {} / {}".format(*baseline)
    worse = any(now > then for now, then in zip(reading, baseline))
    better = any(now < then for now, then in zip(reading, baseline))
    if worse:
        return [], [
            "{}: WARN - {} vs the stamped baseline {} — duplication grew. Not a "
            "gate (D-7): investigate whether the new duplicate pairs a fix that "
            "wants a shared step (0->A->B), then re-stamp deliberately with the "
            "reason, in docs/stack.ini [dupes-census].".format(NAME, measured, stamped)
        ]
    if better:
        return [], [
            "{}: {} vs the stamped baseline {} — the census improved. Re-stamp "
            "docs/stack.ini [dupes-census] downward in this commit, per its own "
            "rule.".format(NAME, measured, stamped)
        ]
    return ["{}: OK - {}, unchanged from baseline.".format(NAME, measured)], []
