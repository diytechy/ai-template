"""The architecture suggestions on the How-SW tab: checks A and C, advisory.

The dashboard's software-architecture view gains one section, rendered from
the two checks' one call (`arch_checks.domain_check`,
`arch_checks.dependency_matrices`): the value-domain findings by class with
any notice that a half had no input, and the per-component dependency
matrices, the decomposition candidates first, each with its matrix grid, its
hubs, its clusters and the endpoints it could not place, then the
component-level edges, the cross-component cycles and the modules in no
component. Bannered as advice: nothing on it gates, and a reviewer judges a
candidate against the decomposition rubric before anything is cut.

A view: it takes the checks' answers and returns markup, writes nothing, and
imports no lifecycle service (`tests/test_import_layers.py`). "" when there is
nothing to show, no finding, no notice and no component of two or more
modules, so a scaffold's dashboard renders as before.

Component: CMP-009
Requests: IF-333
"""

import arch_checks

from .traj_render import esc

SUGGEST_STYLE = (
    "<style>#sw .arch-suggest{margin:.4rem 0;}"
    "#sw .arch-suggest>summary{cursor:pointer;font-weight:600;}"
    "#sw .arch-suggest pre{overflow-x:auto;background:var(--surface);"
    "border:1px solid var(--border);border-radius:var(--r-ctl);padding:.6rem;"
    "font-size:var(--tiny);line-height:1.2;}"
    "#sw .arch-suggest table{border-collapse:collapse;}"
    "#sw .arch-suggest th,#sw .arch-suggest td{border:1px solid var(--border);"
    "padding:.2rem .4rem;text-align:left;}</style>"
)

BANNER = (
    '<p class="cap">Advisory suggestions only: checks A and C are evidence for '
    "a reviewer, never a gate. A decomposition candidate is cut only when a "
    "reviewer argues the cut against <code>docs/rubrics/architecture-"
    "decomposition.md</code>; the matrices are built from imports and role "
    "tags, so each endpoint they could not place is named.</p>\n"
)


def _domain_section(check):
    counts = {c: 0 for c in arch_checks.DOMAIN_CLASSES}
    for f in check.findings:
        counts[f.cls] += 1
    summary = "Value domains (check A): {} finding(s) — {}".format(
        len(check.findings),
        ", ".join("{} {}".format(c, n) for c, n in counts.items()),
    )
    items = "".join("<li>{}</li>".format(esc(str(f))) for f in check.findings)
    notes = "".join('<p class="cap">{}</p>'.format(esc(n)) for n in check.notices)
    return '<details class="arch-suggest"><summary>{}</summary>{}{}</details>'.format(
        esc(summary), "<ul>{}</ul>".format(items) if items else "", notes
    )


def _grid(matrix):
    """The module matrix as text: one numbered row per module, a mark where
    the row's module imports the column's."""
    index = {m: i for i, m in enumerate(matrix.modules)}
    marks = {(index[a], index[b]) for a, b in matrix.edges}
    width = len(str(len(matrix.modules)))
    lines = [
        "{:>{w}} {}".format(
            i + 1,
            "".join(
                "x" if (i, j) in marks else "." for j in range(len(matrix.modules))
            ),
            w=width,
        )
        for i in range(len(matrix.modules))
    ]
    key = ["{:>{w}} {}".format(i + 1, m, w=width) for i, m in enumerate(matrix.modules)]
    return "\n".join(lines + [""] + key)


def _unplaced(matrix):
    """A component's unplaced endpoints as markup, or "" for none."""
    if not matrix.missing:
        return ""
    return "<p>Endpoints not placed:</p><ul>{}</ul>".format(
        "".join("<li>{}</li>".format(esc(x)) for x in matrix.missing)
    )


def _component(matrix):
    if matrix.vacuous:
        return "<li>{}: {} module(s), vacuous{}</li>".format(
            esc(matrix.component), len(matrix.modules), _unplaced(matrix)
        )
    head = "{} — {} modules, propagation cost {:.2f}{}".format(
        matrix.component,
        len(matrix.modules),
        matrix.propagation,
        ", candidate: " + matrix.why if matrix.candidate else "",
    )
    parts = ["<pre>{}</pre>".format(esc(_grid(matrix)))]
    parts.append(
        "<p>Hubs excluded: {}</p>".format(esc(", ".join(matrix.hubs) or "none"))
    )
    parts += [
        "<p>Cluster {}: {}</p>".format(i + 1, esc(", ".join(c)))
        for i, c in enumerate(matrix.clusters)
    ]
    parts.append(_unplaced(matrix))
    return '<li><details class="arch-suggest"><summary>{}</summary>{}</details></li>'.format(
        esc(head), "".join(parts)
    )


def _matrix_section(report):
    candidates = sum(1 for m in report.components if m.candidate)
    rows = "".join(
        "<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td>"
        "<td>{}</td></tr>".format(
            esc(m.component),
            len(m.modules),
            len(m.edges),
            "" if m.vacuous else "{:.2f}".format(m.propagation),
            len(m.clusters),
            esc(m.why) if m.candidate else "",
            len(m.missing),
        )
        for m in report.components
    )
    table = (
        "<table><tr><th>Component</th><th>Modules</th><th>Import edges</th>"
        "<th>Propagation cost</th><th>Clusters</th><th>Candidate</th>"
        "<th>Endpoints not placed</th></tr>{}</table>".format(rows)
    )
    rest = [
        "edge {} -> {}: {}".format(
            a, b, ", ".join("{} {}".format(k, n) for k, n in sorted(kinds.items()))
        )
        for (a, b), kinds in sorted(report.edges.items())
    ]
    rest += ["cycle: " + " <-> ".join(c) for c in report.cycles]
    rest += list(report.missing)
    tail = "<ul>{}</ul>".format("".join("<li>{}</li>".format(esc(x)) for x in rest))
    summary = "Component dependency matrices (check C): {} candidate(s)".format(
        candidates
    )
    return (
        '<details class="arch-suggest"><summary>{}</summary>{}<ul>{}</ul>{}</details>'
    ).format(
        esc(summary),
        table,
        "".join(_component(m) for m in report.components),
        tail if rest else "",
    )


def arch_suggestions_block(root):
    """The How-SW section for `root`, or "" when it has nothing to show.

    Implements: SR-253, LLR-627, LLR-628
    """
    check = arch_checks.domain_check(root)
    report = arch_checks.dependency_matrices(root)
    shown = [m for m in report.components if not m.vacuous or m.missing]
    if not (check.findings or check.notices or shown or report.missing):
        return ""
    return (
        "\n<h2>Architecture suggestions (advisory)</h2>\n"
        + BANNER
        + SUGGEST_STYLE
        + _domain_section(check)
        + _matrix_section(report)
    )
