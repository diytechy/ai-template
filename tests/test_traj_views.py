"""gen_trajectory.py — the What / When / How-SW views (WI-277: split verbatim
from tests/test_gen_trajectory.py along the WI-280 production seams; this
module's subject is `traj_views.py`).

One view family per section: the How-SW panel (module map, interface seams,
containerization by component and its nesting), the When roadmap's
phase→workstream→work-item tiering (WI-272 status carry, the drill/breadcrumb
descent, the collapse thresholds), and the What icicle's own scale-earned
collapse plus the T7/T4 fit contracts — scale-to-fit with a legibility floor,
and no label ink outside the block it belongs to.

Implements: TC-251
"""

import html
import math
import re
import shutil

import pytest

from conftest import ROOT, load_script
from traj_fixtures import (
    _every_emitter_document,
    write_arch_src,
    write_cont_src,
    CONT_CMPS,
    CONT_COMPONENTS,
    CONT_LLRS,
    cmp_row,
    if_row,
    LLRS,
    SMALL_WIS,
    TIER_HDR,
    TIER_UNION_WIS,
    _layer_with,
    containerize,
    declare_cont,
    gen,
    html_of,
    make_repo,
    tiered_repo,
    write_frame,
    FRAME,
)


# --- WI-450: an atomic snapshot for the two real-meta-repo-reading tests ------
# `test_meta_component_top_view_smoke` and the WI-435 when/how drill test below
# both deliberately read the REAL repo's own source tree and live
# registries (they exist to check the META repo's own state, not synthetic
# data) — but they used to read ROOT live, and a concurrent regeneration in
# another checkout of this same machine (gen_arch_map.py / gen_trajectory.py
# rewriting these same files mid-read) could torn-read them and fail the test
# spuriously (observed twice, WI-449). The functions under test only take
# `root` as a plain parameter, so nothing forces the read to be ROOT itself:
# copying the exact files they read into an isolated tmp_path ONCE, before
# either test starts parsing, makes the read atomic without changing what it
# reads — real-repo semantics preserved, just insulated from a torn read.
_REAL_ROOT_INPUTS = (
    # WI-455: the arch inventory reads the SOURCE TREE under the declared
    # [paths] src root (docs/architecture.md retired as the way-station), so
    # the snapshot copies the scripts tree + the profile that names it.
    "project-trajectory/scripts",
    "docs/stack.ini",
    "docs/requirements/low-level-requirements.toml",
    "docs/requirements/components.toml",
    "docs/requirements/interfaces.toml",
    "docs/requirements/system-requirements.toml",
    "docs/work",  # the folder WI registry (check_trajectory.read_registry_rows)
    # WI-509: read_registry_rows unions docs/work with its terminal sibling
    # (kitlib.registry.spec_roots, since the WI-504/OI-55 archive split) so a
    # snapshot missing this one silently under-counted every closed WI - a gap
    # invisible while the live open-WI population stayed diverse enough to
    # clear this test's own >3-phases-or->3-workstreams threshold, and no
    # longer: a routine WI close thinned the open set below it and reddened
    # `when_view` to None on a `root` that was already wrong, not on new
    # rendering logic.
    "docs/archive/work",
)


def _real_repo_snapshot(tmp_path):
    """Copy the real ROOT's registry inputs the drill/top-view code paths read
    into `tmp_path`, and return `tmp_path` to use as the `root` arg in their
    place. See the WI-450 note above for why."""
    for rel in _REAL_ROOT_INPUTS:
        src = ROOT / rel
        if not src.exists():
            continue
        dst = tmp_path / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.is_dir():
            shutil.copytree(src, dst)
        else:
            shutil.copy2(src, dst)
    return tmp_path


def test_how_sw_view_renders_from_the_module_map(tmp_path):
    """Implements: TC-078, TC-038"""
    # WI-039: with a committed symbol-mode module map, PROJECT_STATE gains the
    # How (SW architecture) view — a view of the code-map view; without one
    # (files-mode / absent) the tab is simply omitted.
    make_repo(tmp_path)
    assert gen(tmp_path).returncode == 0
    assert "How (SW architecture)" not in html_of(tmp_path)
    write_arch_src(tmp_path)
    assert gen(tmp_path).returncode == 0
    text = html_of(tmp_path)
    assert 'data-tab="sw"' in text and "How (SW architecture)" in text
    assert "src/m" in text and "add" in text


def test_the_software_view_keeps_modules_with_a_public_function_and_files_mode_omits_it(
    tmp_path,
):
    """Implements: TC-078"""
    # The view's modules are those the source scan finds carrying at least one
    # public function: a module holding only a class, or only a private
    # function, is left out. Under the declared files mode the scan gives the
    # view no module, and the tab is omitted.
    gt = load_script("gen_trajectory")
    make_repo(tmp_path)
    write_arch_src(tmp_path)
    (tmp_path / "src" / "klass.py").write_text(
        '"""A class only."""\n\n\nclass Thing:\n    def run(self):\n        return 1\n',
        encoding="utf-8",
    )
    (tmp_path / "src" / "priv.py").write_text(
        '"""Private only."""\n\n\ndef _hidden():\n    return 1\n', encoding="utf-8"
    )
    assert [m["name"] for m in gt.sw_modules(tmp_path)] == ["src/m"]
    (tmp_path / "docs" / "stack.ini").write_text(
        "[arch-map]\nmode = files\n", encoding="utf-8"
    )
    assert gt.sw_modules(tmp_path) == []
    assert gen(tmp_path).returncode == 0
    assert "How (SW architecture)" not in html_of(tmp_path)


def test_cycle_refuses_to_render(tmp_path):
    """Implements: TC-038"""
    make_repo(
        tmp_path,
        "WI-001,A,scripts,,WI-002,queued,d\nWI-002,B,scripts,,WI-001,queued,d\n",
    )
    proc = gen(tmp_path)
    assert proc.returncode == 1 and "cycle" in proc.stderr
    assert "gen_trajectory: ERROR - dependency cycle" in proc.stderr
    assert not (tmp_path / "PROJECT_STATE.html").exists()
    # An id the check's loader refuses is refused the same way: a malformed
    # work-item id is printed on its error line and nothing is written.
    bad = tmp_path / "bad"
    make_repo(bad, "WI-001,A,scripts,,,queued,d\nWI-abc,B,scripts,,,queued,d\n")
    proc = gen(bad)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "gen_trajectory: ERROR - malformed work-item id" in proc.stderr
    assert not (bad / "PROJECT_STATE.html").exists()


# --- WI-056: the How-SW panel becomes a real interface graph --------------------


def test_how_sw_graph_renders_seams(tmp_path):
    # With a committed module map AND declared seams, the How-SW panel gains the
    # interface graph (module + file + external nodes, IF-labeled edges); the
    # render is byte-deterministic so --check stays stable. These are the
    # endpoint shapes a row held before rows named components (WI-1022): the
    # trace check now refuses them, so TC-081 cites the component and party
    # shapes below instead (WI-1048), and this pins the renderer's older arm.
    make_repo(tmp_path)
    write_arch_src(tmp_path)
    (tmp_path / "docs" / "requirements" / "interfaces.toml").write_text(
        if_row("IF-001", "src/m", "downstream adopter", "cli")
        + if_row("IF-002", "docs/stack.ini", "src/m", "file"),
        encoding="utf-8",
    )
    assert gen(tmp_path).returncode == 0
    text = html_of(tmp_path)
    assert "How (SW architecture)" in text
    assert "IF-001" in text and "swarrow" in text  # a labeled edge + the marker
    assert "downstream adopter" in text and "stack.ini" in text  # ext + file nodes
    first = text
    assert gen(tmp_path).returncode == 0
    assert html_of(tmp_path) == first  # deterministic


def test_how_sw_stays_a_table_without_seams(tmp_path):
    """Implements: TC-081"""
    # No IF rows -> the panel keeps the bare module table (graph earned by seams);
    # no graph marker leaks into the render.
    make_repo(tmp_path)
    write_arch_src(tmp_path)
    assert gen(tmp_path).returncode == 0
    text = html_of(tmp_path)
    assert "How (SW architecture)" in text
    assert "swarrow" not in text
    assert '<table class="swmap">' in sw_section(tmp_path)


def test_how_sw_graph_draws_component_and_party_nodes(tmp_path):
    """A row names components and external parties (WI-1022), so with no
    component holding a module the flat graph draws each seam as one edge,
    labeled with its id, between a component node and a component or party
    node; a second render is byte-identical.

    Implements: TC-081"""
    make_repo(tmp_path)
    write_arch_src(tmp_path)
    (tmp_path / "docs" / "requirements" / "interfaces.toml").write_text(
        if_row("IF-001", "CMP-001", "CMP-002")
        + if_row("IF-002", "CMP-001", "external:downstream adopter", "cli"),
        encoding="utf-8",
    )
    assert gen(tmp_path).returncode == 0
    sw = sw_section(tmp_path)
    assert 'class="cmptree"' not in sw  # no component holds a module: flat
    nodes = set(re.findall(r"<g><title>([^<]*)</title>", sw))
    assert nodes == {
        "CMP-001 (component)",
        "CMP-002 (component)",
        "external:downstream adopter (external)",
    }
    labels = re.findall(r'<text class="swlab"[^>]*>([^<]*)</text>', sw)
    assert sorted(labels) == ["IF-001", "IF-002"]
    assert sw.count('marker-end="url(#swarrow)"') == 2
    first = html_of(tmp_path)
    assert gen(tmp_path).returncode == 0
    assert html_of(tmp_path) == first


def _flat_kinds_and_legend(gt, root):
    """The flat How-SW panel's drawn `{(kind, fill)}` and its legend's
    `[(swatch background, words)]`, rendered in-process as the generator
    renders it when no component holds a module."""
    mods = gt.sw_modules(root)
    assert gt.sw_containment(root, mods) is None  # no component holds a module
    _tab, panel = gt._sw_panel(mods, gt.sw_graph(root, mods))
    drawn = set(
        re.findall(r'<g><title>[^<]*\((\w+)\)</title><rect [^>]*fill="([^"]*)"', panel)
    )
    (legend,) = re.findall(r'<div class="legend">(.*?)</div>', panel)
    entries = re.findall(
        r'<span><i style="background:([^;"]*)[^"]*"></i>([^<]*)</span>', legend
    )
    return drawn, entries


def test_the_flat_graph_legend_names_every_node_kind_it_draws(tmp_path, monkeypatch):
    """With no component holding a module, rows reaching a component, a
    module, a file and an external party make the flat graph draw all four
    node kinds, and its legend names each kind it draws, in words opening
    with the kind's name, beside a swatch of the fill its nodes are drawn
    with. A kind the palette gains fails here until the fixture draws it, and
    a changed fill moves the node and its swatch together: the swatch is the
    node's own fill, not a second copy of it (WI-1054).

    Implements: TC-508"""
    make_repo(tmp_path)
    write_arch_src(tmp_path)
    (tmp_path / "docs" / "requirements" / "interfaces.toml").write_text(
        if_row("IF-001", "CMP-001", "external:downstream adopter", "cli")
        + if_row("IF-002", "docs/stack.ini", "src/m", "file"),
        encoding="utf-8",
    )
    gt = load_script("gen_trajectory")
    drawn, legend = _flat_kinds_and_legend(gt, tmp_path)
    assert {kind for kind, _fill in drawn} == set(gt.SW_NODE_FILL)
    for kind, fill in sorted(drawn):
        named = [w for s, w in legend if s == fill and w.split()[0] == kind]
        assert named, "the legend omits the {} node ({}): {}".format(kind, fill, legend)
    monkeypatch.setitem(gt.SW_NODE_FILL, "component", "#0a0b0c")
    drawn, legend = _flat_kinds_and_legend(gt, tmp_path)
    assert ("component", "#0a0b0c") in drawn
    assert ("#0a0b0c", "component") in legend


def _drill_wires(sw):
    """`{(from block, to block, title)}` over every How-SW drill layer."""
    wires = set()
    for _lid, svg in re.findall(
        r'<div class="layer" data-layer="(sw-\d+)"[^>]*>(.*?)</div>', sw, re.S
    ):
        wires.update(
            re.findall(
                r'<path class="wire"[^>]*data-from="([^"]*)" data-to="([^"]*)"'
                r"[^>]*><title>([^<]*)</title>",
                svg,
            )
        )
    return wires


def test_a_component_endpoint_wires_to_its_components_block(tmp_path):
    """A component endpoint is wired to its component's block at the layer
    that shows that block: two parts of one component meet inside it, a part's
    seam to another top-level component is the parent's wire at the top, and
    a party is a block of its own beside the component it meets.

    Implements: TC-081"""
    containerize(tmp_path)
    req = tmp_path / "docs" / "requirements"
    (req / "components.toml").write_text(
        CONT_CMPS
        + cmp_row("CMP-003", "Left", part_of="CMP-001")
        + cmp_row("CMP-004", "Right", part_of="CMP-001"),
        encoding="utf-8",
    )
    declare_cont(tmp_path, {"mod_a": "CMP-003", "mod_b": "CMP-004"})
    (req / "interfaces.toml").write_text(
        if_row("IF-001", "CMP-003", "CMP-004")
        + if_row("IF-002", "CMP-003", "CMP-002")
        + if_row("IF-003", "CMP-002", "external:git", "git"),
        encoding="utf-8",
    )
    assert gen(tmp_path).returncode == 0
    sw = sw_section(tmp_path)
    parent = _sw_layer_with(sw, 'data-node="cmp:CMP-003"')
    assert "cmp:CMP-004" in parent and "cmp:CMP-002" not in parent
    top = _sw_layer_with(sw, 'data-node="cmp:CMP-002"')
    assert 'data-node="ext:external:git"' in top
    assert _drill_wires(sw) == {
        ("cmp:CMP-003", "cmp:CMP-004", "IF-001"),
        ("cmp:CMP-001", "cmp:CMP-002", "IF-002"),
        ("cmp:CMP-002", "ext:external:git", "IF-003"),
    }


# --- WI-455: the System-context view (the depth-0 frame, rendered) -------------
#
# Sitting-2 decision 8 ruled the boundary record SATISFIED by a derived view, so
# these pin the derivation, not a drawing: the counts and ids come off
# external.toml, the realizing rows are joined from interfaces.toml, and an
# adjudicated no-tie-back is stated with the reason its row records.


def sw_section(root):
    return html_of(root).split('id="sw"', 1)[1].split("</section>", 1)[0]


@pytest.mark.parametrize("short_first", (False, True))
def test_wi750_context_captions_fit_the_emitted_gap(tmp_path, short_first):
    import xml.etree.ElementTree as ET

    make_repo(tmp_path)
    write_frame(tmp_path)
    assert gen(tmp_path).returncode == 0
    size = float(re.search(r"--nsub:([\d.]+)px", html_of(tmp_path)).group(1))
    per_char = math.ceil(0.65 * size)
    assert 0.65 <= per_char / size <= 0.85
    gt = load_script("gen_trajectory")
    assert gt.traj_context._BSUB_CH == per_char
    frame = load_script("traj_parse").frame_context(ROOT)
    # Exercise the real long captions plus an uncut one, without editing the frame.
    if short_first:
        frame["crossings"][0]["carries"] = "short"
    svg = ET.fromstring(gt.traj_context._context_svg(frame, "project"))
    system = svg.find(".//g[@data-node='system']/rect")
    parties = svg.findall(".//g[@class='ctxent']/rect")
    left = max(float(r.get("x")) + float(r.get("width")) for r in parties)
    right = float(system.get("x"))
    captions = svg.findall(".//text[@class='ctxwsub']")
    assert len(captions) == len(frame["crossings"])
    for caption, crossing in zip(captions, frame["crossings"]):
        x = float(caption.get("x"))
        half = len(caption.text) * per_char / 2
        assert left + 6 <= x - half <= x + half <= right - 6
        full = " ".join(crossing["carries"].split())
        assert caption.text == full or caption.text.endswith("…")
        assert full in svg.find(".//g[@data-edge='%s']/title" % crossing["id"]).text
    if short_first:
        assert captions[0].text == "short"
    children = list(svg)
    system_group = svg.find(".//g[@data-node='system']")
    assert all(
        children.index(g) > children.index(system_group)
        for g in svg.findall(".//g[@data-edge]")
        if "ctxcross" in g.get("class", "")
    )


def test_wi750_context_relationship_labels_clear_their_curves():
    import xml.etree.ElementTree as ET

    gt = load_script("gen_trajectory")
    frame = load_script("traj_parse").frame_context(ROOT)
    svg = ET.fromstring(gt.traj_context._context_svg(frame, "project"))
    relations = svg.findall(".//g[@class='ctxrel']")
    assert any(g.get("data-edge") == "REL-002" for g in relations)
    per_char = math.ceil(0.65 * gt.NODE_TYPE_PX["nsub"])
    for rel in relations:
        nums = list(map(float, re.findall(r"-?[\d.]+", rel.find("path").get("d"))))
        x0, y0, qx, qy, x1, y1 = nums
        label = rel.find("text")
        lx, ly = float(label.get("x")), float(label.get("y"))
        half = len(label.text) * per_char / 2
        if label.get("text-anchor") == "end":
            lx -= half
        for i in range(201):
            t = i / 200
            x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * qx + t * t * x1
            y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * qy + t * t * y1
            assert not (
                lx - half - 2 <= x <= lx + half + 2
                and ly - gt.NODE_TYPE_PX["nsub"] - 2 <= y <= ly + 3
            ), rel.get("data-edge")


def _wi750_segments(layer):
    return {
        (a, b): list(zip(points, points[1:]))
        for d, a, b in re.findall(
            r'<path class="wire" d="([^"]+)" data-from="([^"]+)" data-to="([^"]+)"',
            layer,
        )
        for points in [
            [
                tuple(map(float, p.split(",")))
                for p in re.findall(r"[ML](-?[\d.]+,-?[\d.]+)", d)
            ]
        ]
    }


def test_wi750_how_nested_lanes_do_not_cross(tmp_path):
    gt = load_script("gen_trajectory")
    root = _real_repo_snapshot(tmp_path)
    _, panel = gt.sw_containment(root, gt.sw_modules(root))
    routes = _wi750_segments(
        re.search(
            r'<div class="layer" data-layer="sw-0"[^>]*>(.*?)</div>', panel, re.S
        ).group(1)
    )
    for pair in (
        (("cmp:CMP-007", "cmp:CMP-006"), ("cmp:CMP-008", "cmp:CMP-006")),
        (("cmp:CMP-006", "cmp:CMP-007"), ("cmp:CMP-006", "cmp:CMP-008")),
    ):
        for a, b in routes[pair[0]]:
            for c, d in routes[pair[1]]:
                # These explicit ports are distinct: even a T-junction or shared
                # vertical makes two independently selectable wires ambiguous.
                if a[0] == b[0] and c[1] == d[1]:
                    assert not (
                        min(c[0], d[0]) <= a[0] <= max(c[0], d[0])
                        and min(a[1], b[1]) <= c[1] <= max(a[1], b[1])
                    ), pair
                if a[1] == b[1] and c[0] == d[0]:
                    assert not (
                        min(a[0], b[0]) <= c[0] <= max(a[0], b[0])
                        and min(c[1], d[1]) <= a[1] <= max(c[1], d[1])
                    ), pair
                if a[0] == b[0] == c[0] == d[0]:
                    assert max(min(a[1], b[1]), min(c[1], d[1])) > min(
                        max(a[1], b[1]), max(c[1], d[1])
                    ), pair


def test_wi750_when_trunks_clear_sibling_output_fans(tmp_path):
    gt = load_script("gen_trajectory")
    root = _real_repo_snapshot(tmp_path)
    ct = load_script("check_trajectory")
    wis, integrity = ct.load_wis(ct.read_registry_rows(root / ct.WI_CSV))
    assert not integrity
    layer = _layer_with(gt.when_view(root, wis), 'data-tier="phase"')
    routes = _wi750_segments(layer)
    # Phase aggregation contains reciprocal dependencies (1 <-> unphased).
    # Hence a return route is unavoidable under the fixed port convention.
    # This pins that limitation, not a claim that all perimeter crossings are
    # unavoidable: their joint minimisation is the stopped WI-750 router part.
    assert ("1", "unphased") in routes and ("unphased", "1") in routes
    assert any(segments[-1][1][0] < segments[0][0][0] for segments in routes.values())
    for node in ("1+5", "4"):
        block = re.search(
            r'data-node="%s"[^>]*>.*?</g>' % re.escape(node), layer
        ).group()
        rect = re.search(
            r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', block
        )
        x, y, w, h = map(float, rect.groups())
        columns = sorted(set(map(float, re.findall(r'<rect x="([\d.]+)"', layer))))
        fan_reach = (next(cx for cx in columns if cx > x) - x - w) / 2
        port_ys = list(
            map(
                float,
                re.findall(
                    r'<circle class="port out wire-port" cx="[^"]+" cy="([^"]+)"', block
                ),
            )
        )
        assert port_ys
        fan_top, fan_bottom = min(port_ys) - gt.PORT_R, max(port_ys) + gt.PORT_R
        for endpoints, segments in routes.items():
            if node in endpoints:
                continue
            for a, b in segments:
                assert not (
                    a[0] == b[0]
                    and x + w < a[0] < x + w + fan_reach
                    and min(a[1], b[1]) < fan_bottom
                    and max(a[1], b[1]) > fan_top
                ), (node, endpoints, a, b)


def test_context_view_renders_the_declared_frame(tmp_path):
    """Implements: TC-196"""
    make_repo(tmp_path)
    write_arch_src(tmp_path)
    write_frame(tmp_path)
    (tmp_path / "docs" / "requirements" / "interfaces.toml").write_text(
        if_row(
            "IF-001",
            "src/m",
            "external:downstream adopter",
            "cli",
            interface_to_external="B-01",
        ),
        encoding="utf-8",
    )
    assert gen(tmp_path).returncode == 0
    sw = sw_section(tmp_path)
    # the frame's own census, derived — never a hand-typed caption
    assert "2 entities · 2 crossing(s) · 1 relationship(s)" in sw
    # every declared row reaches the diagram, including the party that holds no
    # crossing at all (it keeps a card; it simply has no wire)
    for node in ('data-node="EXT-001"', 'data-node="EXT-002"', 'data-node="system"'):
        assert node in sw
    assert 'data-edge="B-01"' in sw and 'data-edge="B-02"' in sw
    assert 'data-edge="REL-001"' in sw
    # direction is read from the SYSTEM: `out` heads at the party, `in` at us
    assert 'marker-start="url(#ctxarrow)"' in sw  # B-01, out
    assert 'marker-end="url(#ctxarrow)"' in sw  # B-02, in
    # the tie-back is JOINED from interfaces.toml, and the crossing nothing
    # realizes says so — in the table and by drawing dashed
    assert "<code>IF-001</code>" in sw
    assert "none — declared, not yet realized" in sw
    assert 'class="ctxcross unrealized"' in sw
    # the relationship carries no interface vocabulary, only its own row
    assert "hands-off" in sw and "a flow this system is not a party to" in sw
    # the system card is named for the project, not for a literal
    assert "demoproj" in sw
    first = html_of(tmp_path)
    assert gen(tmp_path).returncode == 0
    assert html_of(tmp_path) == first  # deterministic -> --check stays stable


_CTX_LONG_NAME = "Downstream adopter of the delivered package, at scale"


def _ctx_rect(svg, cls, node):
    """`(x, y, width, height)` of the card `<g class=cls data-node=node>`."""
    found = re.search(
        r'<g class="{}" data-node="{}">.*?<rect x="([\d.]+)" y="([\d.]+)" '
        r'width="([\d.]+)" height="([\d.]+)"'.format(cls, node),
        svg,
    )
    return tuple(float(v) for v in found.groups())


def _ctx_wire_y(svg, edge):
    found = re.search(
        r'data-edge="{}">.*?<path class="ctxwire" d="M[\d.]+,([\d.]+) L'.format(edge),
        svg,
    )
    return float(found.group(1))


def _ctx_parts(root):
    """The context diagram's SVG and the markup after it (its tables)."""
    sw = sw_section(root)
    start = sw.index('<svg class="ctxsvg"')
    end = sw.index("</svg>", start)
    return sw[start:end], sw[end:]


def test_the_context_view_spans_a_partys_card_over_its_lanes_and_tables_every_cell(
    tmp_path,
):
    """Implements: TC-196"""
    make_repo(tmp_path)
    write_arch_src(tmp_path)
    write_frame(
        tmp_path, FRAME.replace('"Downstream adopter"', '"%s"' % _CTX_LONG_NAME)
    )
    assert gen(tmp_path).returncode == 0
    svg, tables = _ctx_parts(tmp_path)
    # Self-contained: every marker the diagram references is defined inside it.
    for ref in set(re.findall(r"url\(#([\w-]+)\)", svg)):
        assert 'id="{}"'.format(ref) in svg, ref
    # One lane per crossing; the party holding both keeps ONE card spanning them.
    y1, y2 = _ctx_wire_y(svg, "B-01"), _ctx_wire_y(svg, "B-02")
    assert y1 != y2
    x, y, w, h = _ctx_rect(svg, "ctxent", "EXT-001")
    assert svg.count('data-node="EXT-001"') == 1
    assert y < min(y1, y2) and y + h > max(y1, y2)
    # The system opposite the parties; the relationship bowed clear of it, to
    # the parties' far side, carrying no interface vocabulary.
    assert _ctx_rect(svg, "ctxsys", "system")[0] > x + w
    rel = re.search(r'<g class="ctxrel" data-edge="REL-001">.*?</g>', svg).group(0)
    assert float(re.search(r" Q([\d.]+),", rel).group(1)) < x
    assert "IF-" not in rel
    # The card truncates the long name; the three tables carry every cell whole.
    assert re.search(r'class="ctxname"[^>]*>([^<]*)<', svg).group(1) != _CTX_LONG_NAME
    for cell in (
        _CTX_LONG_NAME,
        "The team that adopts the package.",
        "A source this project vendors from.",
        "the delivered package",
        "adopter feedback",
        "hands-off",
        "a flow this system is not a party to",
    ):
        assert cell in tables, cell


def test_context_view_states_an_untied_external_endpoint_with_its_reason(tmp_path):
    """Implements: TC-196"""
    # The adjudicated absences (WI-455 slice 2) are part of the boundary record:
    # an `external:` endpoint that realizes NO crossing renders with the reason
    # its own row states, rather than being silently dropped from the frame.
    make_repo(tmp_path)
    write_arch_src(tmp_path)
    write_frame(tmp_path)
    reason = "No tie-back: git is not a party of its own in this frame."
    (tmp_path / "docs" / "requirements" / "interfaces.toml").write_text(
        if_row("IF-002", "external:git", "src/m", "git", notes=reason),
        encoding="utf-8",
    )
    assert gen(tmp_path).returncode == 0
    sw = sw_section(tmp_path)
    assert "External endpoints that tie back to no crossing" in sw
    assert "IF-002" in sw and "external:git" in sw and reason in sw


def test_context_view_renders_above_the_derived_structure(tmp_path):
    """Implements: TC-196"""
    # Reading order is the point: what is outside and what crosses is settled
    # before what the inside is built of, so the context view splices in at the
    # TOP of the How panel — above the module map, not appended after it.
    make_repo(tmp_path)
    write_arch_src(tmp_path)
    write_frame(tmp_path)
    assert gen(tmp_path).returncode == 0
    sw = sw_section(tmp_path)
    assert sw.index("System context (the depth-0 frame)") < sw.index("The module map")


def test_context_view_omitted_and_byte_identical_without_a_frame(tmp_path):
    """Implements: TC-196"""
    # The vacuity guarantee (the Knowledge-tab idiom): a project that declares no
    # boundary does not create the file, and the artifact is byte-for-byte what
    # it was before this view existed. Proven by round-trip.
    make_repo(tmp_path)
    write_arch_src(tmp_path)
    assert gen(tmp_path).returncode == 0
    without = (tmp_path / "PROJECT_STATE.html").read_bytes()
    assert b"ctxsvg" not in without

    write_frame(tmp_path)
    assert gen(tmp_path).returncode == 0
    assert b"ctxsvg" in (tmp_path / "PROJECT_STATE.html").read_bytes()

    (tmp_path / "docs" / "requirements" / "external.toml").unlink()
    assert gen(tmp_path).returncode == 0
    assert (tmp_path / "PROJECT_STATE.html").read_bytes() == without


def test_a_template_only_frame_renders_the_vacuous_view(tmp_path):
    """Implements: TC-196"""
    # A freshly bootstrapped scaffold HAS an external.toml — the blank form, whose
    # rows all end `-000`. Those are example rows everywhere else in the kit and
    # they are here too: the view stays vacuous rather than rendering the
    # template's own placeholder prose as this project's boundary.
    make_repo(tmp_path)
    write_arch_src(tmp_path)
    assert gen(tmp_path).returncode == 0
    without = (tmp_path / "PROJECT_STATE.html").read_bytes()
    write_frame(
        tmp_path,
        (
            ROOT / "project-trajectory" / "registries" / "external.template.toml"
        ).read_text(encoding="utf-8"),
    )
    assert gen(tmp_path).returncode == 0
    assert (tmp_path / "PROJECT_STATE.html").read_bytes() == without


def test_context_view_alone_earns_the_how_tab(tmp_path):
    """Implements: TC-196"""
    # No symbol inventory yet (files-mode / pre-code) but a declared frame: the
    # tab still renders, for the flows block's reason — a boundary is architecture
    # before there is an inside to map, and it is the earliest of the three.
    make_repo(tmp_path)
    write_frame(tmp_path)
    assert gen(tmp_path).returncode == 0
    text = html_of(tmp_path)
    assert 'data-tab="sw"' in text and "System context (the depth-0 frame)" in text
    assert "The module map" not in text


def _sw_layer_with(sw, marker):
    """The SVG of the first How-SW drill `.layer` whose blocks carry `marker`."""
    for _lid, svg in re.findall(
        r'<div class="layer" data-layer="(sw-\d+)"[^>]*>(.*?)</div>', sw, re.S
    ):
        if marker in svg:
            return svg
    raise AssertionError("no sw layer contains " + marker)


def test_how_sw_containerizes_when_components_contain_modules(tmp_path):
    """Implements: TC-087, TC-102"""
    # With a CMP layer that contains modules, the How-SW panel becomes the
    # containerized Simulink-style drill top view (≤10 items), not the flat table.
    containerize(tmp_path)
    assert gen(tmp_path).returncode == 0
    sw = sw_section(tmp_path)
    assert 'class="cmptree"' in sw and 'class="drill"' in sw
    root = _sw_layer_with(sw, 'data-tier="component"')
    assert root.count('data-tier="component"') == 2  # two top-level components
    assert root.count('data-tier="component" data-descend=') == 2  # each descends
    assert "Top view: 2 item" in sw
    # descending CMP-001 reveals its modules + its intra + boundary seams.
    inside = _sw_layer_with(sw, "scripts/mod_a")
    assert "scripts/mod_a" in inside
    assert "IF-003" in inside  # intra-component seam (mod_a -> mod_b)
    assert "IF-004" in inside and "stack.ini" in inside  # boundary seam to a file hub


def test_boundary_aggregation_dedupes_cross_component_edges(tmp_path):
    """Implements: TC-087, TC-089"""
    # IF-001 and IF-002 both cross CMP-001 -> CMP-002; at the top level they
    # aggregate to ONE deduplicated component-to-component wire naming both ids.
    containerize(tmp_path)
    assert gen(tmp_path).returncode == 0
    root = _sw_layer_with(sw_section(tmp_path), 'data-tier="component"')
    titles = re.findall(r'<path class="wire"[^>]*><title>(.*?)</title>', root)
    assert len(titles) == 1  # one aggregated cross-component wire
    assert "IF-001, IF-002" in titles


def test_no_cmp_renders_flat_view_byte_identical(tmp_path):
    """Implements: TC-078, TC-087, TC-088, TC-102"""
    # The vacuity guarantee: render flat (no CMP layer), add the containment
    # (panel changes), remove it, re-render == the original flat bytes exactly.
    make_repo(tmp_path)
    write_cont_src(tmp_path)
    assert gen(tmp_path).returncode == 0
    flat = (tmp_path / "PROJECT_STATE.html").read_bytes()
    assert b'class="cmptree"' not in flat

    req = tmp_path / "docs" / "requirements"
    (req / "low-level-requirements.csv").write_text(CONT_LLRS, encoding="utf-8")
    (req / "components.toml").write_text(CONT_CMPS, encoding="utf-8")
    declare_cont(tmp_path, CONT_COMPONENTS)
    assert gen(tmp_path).returncode == 0
    assert b'class="cmptree"' in (tmp_path / "PROJECT_STATE.html").read_bytes()

    (req / "low-level-requirements.csv").write_text(LLRS, encoding="utf-8")
    (req / "components.toml").unlink()
    write_cont_src(tmp_path)  # the headers out again, with the containment
    assert gen(tmp_path).returncode == 0
    assert (tmp_path / "PROJECT_STATE.html").read_bytes() == flat


def test_containerized_view_is_deterministic_and_check_stable(tmp_path):
    # Built from sorted inputs, no clocks -> a second render is byte-identical and
    # --check passes (no new freshness exclusion).
    containerize(tmp_path)
    assert gen(tmp_path).returncode == 0
    first = (tmp_path / "PROJECT_STATE.html").read_bytes()
    again = gen(tmp_path)
    assert again.returncode == 0 and "already up to date" in again.stdout
    assert (tmp_path / "PROJECT_STATE.html").read_bytes() == first
    assert gen(tmp_path, "--check").returncode == 0


def test_nested_components_render_inside_their_parent(tmp_path):
    """Implements: TC-087"""
    # A CMP with PartOf renders as a nested component block inside its parent's
    # descend layer, and only the top-level root is a first-view item.
    containerize(tmp_path)
    req = tmp_path / "docs" / "requirements"
    (req / "components.toml").write_text(
        CONT_CMPS + cmp_row("CMP-003", "Sub", part_of="CMP-001"), encoding="utf-8"
    )
    (req / "low-level-requirements.csv").write_text(
        CONT_LLRS.replace(
            "LLR-002,SR-001,B,scripts/mod_b,go,d,(see TC),Accepted,CMP-001",
            "LLR-002,SR-001,B,scripts/mod_b,go,d,(see TC),Accepted,CMP-003",
        ),
        encoding="utf-8",
    )
    declare_cont(tmp_path, {"mod_b": "CMP-003"})
    assert gen(tmp_path).returncode == 0
    sw = sw_section(tmp_path)
    # Still two top-level items (CMP-001 with CMP-003 nested inside, and CMP-002).
    assert "Top view: 2 item" in sw
    assert "CMP-003" in sw  # the nested child is rendered (inside CMP-001)


def test_meta_component_top_view_smoke(tmp_path):
    # Over the real meta repo: 4 right-sized software components, 0 uncontained,
    # within the bound, and sw_containment renders the containerized panel.
    # (WI-441 adopted the P5 narrow-waist partition — CMP-006..009 replaced the
    # retired CMP-001..005, so the top view holds four roots, not five.)
    # WI-450: read a snapshot of ROOT's own inputs, not ROOT live — see the
    # _real_repo_snapshot note above (a concurrent regeneration elsewhere on
    # this machine could otherwise torn-read the live inputs mid-test).
    root = _real_repo_snapshot(tmp_path)
    ct = load_script("check_trajectory")
    v = ct.component_top_view(root)
    assert v["count"] <= ct.TOP_VIEW_MAX
    # A module is CONTAINED by its own `Component:` header (WI-1021); before
    # that, by the `Component` cell of an LLR whose `Module` named it, so a
    # module that had landed ahead of its spine rows read as uncontained. `scripts/baseline_snapshot` was exactly that for one session
    # — the D-9 step-3 program was code-and-tests with registry cells off limits
    # — and it is contained again as of log 2026-08-15h, which minted LLR-173
    # (module `baseline_snapshot.py`, `Component = CMP-006`) with TC-167 and the
    # IF-123..129 seams. So the expectation goes back to EMPTY, which is the
    # stronger form: any module landing ahead of its spine rows reds here, and
    # the allowance no longer has to be renewed by hand.
    assert v["uncontained"] == [], v["uncontained"]
    assert len(v["top_roots"]) == 4
    gt = load_script("gen_trajectory")
    cont = gt.sw_containment(root, gt.sw_modules(root))
    assert cont is not None
    tab, panel = cont
    assert 'data-tab="sw"' in tab and 'class="cmptree"' in panel


# --- WI-087 / SR-051 (rev WI-141): the tiered, Simulink-style drill-down views --
# The When roadmap tiers into phase -> workstream -> work-item block
# LAYERS once a tier holds > 3 members:
# each layer is an SVG diagram of blocks with input/output ports, the aggregated
# cross-tier edges wired between ports (the deduped union of child edges), a
# container block double-clicked (or Enter/Space) to DESCEND one layer and a
# breadcrumb to return (superseding the old <details> expand). A registry below the
# thresholds renders byte-identically to the flat SVG DAG.


# --- WI-272 (review M-2): the registry statuses, four swatches, no rewriting ----
# Six statuses reach the render below. (A seventh, `blocked`, used to ride in as
# a `queued/` spec carrying a `blockref` that `_wi_status` derived back; the
# blockref vocabulary retired at WI-553/OI-70, so `blocked` is no longer
# producible via that mechanism — the WI-384 status word stays in the palette as
# defensive vocabulary, but nothing mints it, so the render cases below drop it.)

SIX_STATUS_WIS = (
    "WI-001,Bootstrap,scripts,SR-001,,done,the adder\n"
    "WI-002,Harness,scripts,SR-001,WI-001,active,\n"
    "WI-003,Release,docs,SR-002,WI-002,queued,\n"
    "WI-004,Someday,docs,SR-002,WI-002,deferred,parked on purpose\n"
    "WI-006,Dropped,docs,SR-002,WI-002,cancelled,won't build\n"
    "WI-007,Sketch,docs,SR-002,WI-002,draft,\n"
)


def test_wi272_deferred_and_blocked_are_never_rewritten_as_queued(tmp_path):
    """review M-2: the dashboard used to clamp every unknown status to `queued`
    — and not just for the swatch. The clamp ran BEFORE the tooltip, the
    accessible name, and the detail JSON were built, so a `deferred` row's own
    detail said `"status": "queued"`. Parked-by-choice and impeded-by-something
    are not ordinary queue work, and this is the repo's advertised state surface,
    so that mislabelling mis-prioritizes real work.

    Sharing a swatch is fine and stays (minting two more hues would worsen the
    live U5 near-duplicate residue); rewriting the STATUS is the defect.

    Implements: TC-038
    """
    make_repo(tmp_path, SIX_STATUS_WIS)
    assert gen(tmp_path).returncode == 0
    page = html_of(tmp_path)

    # All six producible statuses reach the DOM as themselves.
    for status in (
        "done",
        "active",
        "queued",
        "draft",
        "deferred",
        "cancelled",
    ):
        assert 'data-status="{}"'.format(status) in page, (
            "no node carries data-status={} — the DOM lost the true status".format(
                status
            )
        )
        assert '"status": "{}"'.format(status) in page, (
            "the detail JSON never reports {} — it is being rewritten".format(status)
        )
    # the hover title names the row's own status, not its bucket
    assert "WI-004 — Someday (deferred)" in page
    # ...and `deferred` shares `queued`'s swatch, deliberately and visibly: the
    # legend names the grouping rather than leaving the shared colour to imply
    # it is queued, and it still spells out the impeded state in words + glyph.
    gt = load_script("gen_trajectory")
    assert gt.STATUS_BUCKET["deferred"] == "queued"
    assert "not started" in page
    assert gt.STATUS_GLYPH["deferred"] in page, (
        "the legend must show the glyph that tells them apart"
    )


def test_wi272_status_is_carried_through_the_tiered_drill_too(tmp_path):
    # The flat DAG and the tiered drill are separate emitters; M-2 named both.
    # The drill's leaf label is glyph-prefixed per STATUS, so `deferred`, `draft`
    # and `cancelled` differ from `queued` there without any colour at all.
    tiered_repo(tmp_path, TIER_UNION_WIS + SIX_STATUS_WIS.replace("WI-00", "WI-01"))
    assert gen(tmp_path).returncode == 0
    gt = load_script("gen_trajectory")
    # Every WORK-ITEM block across every layer. Two narrowings, both learned by
    # getting them wrong: `_layer_with` returns one layer, so it saw only the
    # first phase/workstream group (done + active — the glyph assertion would
    # have passed vacuously); and `.blab` is the label class of EVERY drill
    # block, so a bare class scan also pulls in phase/workstream containers and
    # the whole How-SW drill, none of which have a status to prefix.
    labels = re.findall(
        r'data-tier="work-item"[^>]*data-label="([^"]*)"', html_of(tmp_path)
    )
    assert labels, "no work-item blocks rendered"
    glyphs = set(gt.STATUS_GLYPH.values())
    assert all(lab[0] in glyphs for lab in labels), labels
    # the parked/terminal minority glyphs actually reached the drill, so this is
    # not vacuous (both would be ○ if the emitter clamped to the bucket)
    assert any(lab[0] == gt.STATUS_GLYPH["deferred"] for lab in labels), labels
    assert any(lab[0] == gt.STATUS_GLYPH["cancelled"] for lab in labels), labels
    assert any(lab[0] == gt.STATUS_GLYPH["draft"] for lab in labels), labels


def test_when_view_tiers_by_phase_above_threshold(tmp_path):
    """Implements: TC-052, TC-057"""
    # > 3 phases -> the When view starts at a layer of 4 phase blocks, each a
    # descend container carrying the per-phase color accent; the count is surfaced.
    tiered_repo(tmp_path, TIER_UNION_WIS)
    assert gen(tmp_path).returncode == 0
    view = html_of(tmp_path)
    assert "Tiered roadmap: 4 phase(s), 4 workstream(s)" in view
    assert view.count('data-tier="phase"') == 4  # one block per phase
    # each phase block is a descend container (double-click / Enter to drill in)
    assert view.count('data-tier="phase" data-descend=') == 4
    # the per-phase colour accent legend renders through the shared component
    # (WI-294b: no longer a bespoke `span.ph` chip idiom)
    assert '<div class="legend"><span><i style="background:' in view


def test_when_view_parent_edge_is_deduped_union_of_child_edges(tmp_path):
    """Implements: TC-052"""
    # The two v1->v2 child edges (WI-001->WI-003 and WI-002->WI-003) aggregate to
    # ONE parent block wire equal to their deduped union, carried as the wire title.
    tiered_repo(tmp_path, TIER_UNION_WIS)
    assert gen(tmp_path).returncode == 0
    phase_layer = _layer_with(html_of(tmp_path), 'data-tier="phase"')
    wire_titles = re.findall(
        r'<path class="wire"[^>]*><title>(.*?)</title>', phase_layer
    )
    # crossing phase pairs v1->v2, v2->v3, v2->v4 -> three aggregated wires
    assert len(wire_titles) == 3
    assert "WI-001→WI-003, WI-002→WI-003" in wire_titles  # deduped union, one wire


def test_when_view_nests_workstream_tier_inside_a_phase(tmp_path):
    """Implements: TC-052"""
    # Within a phase that holds > 3 workstreams the workstream tier fires, nesting
    # phase -> workstream -> work item as descend layers; below the threshold flat.
    body = (
        "WI-001,A1,scripts,SR-001,,done,d,\n"
        "WI-002,A2,docs,SR-001,,done,d,\n"
        "WI-003,A3,unattended,SR-001,,done,d,\n"
        "WI-004,A4,self-adoption,SR-001,,done,d,\n"  # v1 spans 4 workstreams
        "WI-005,B1,scripts,SR-002,WI-001,active,d,\n"  # v2, one workstream -> flat
        "WI-006,C1,scripts,SR-003,WI-005,queued,d,\n"
        "WI-007,D1,scripts,SR-004,WI-006,queued,d,\n"
    )
    tiered_repo(tmp_path, body)
    assert gen(tmp_path).returncode == 0
    view = html_of(tmp_path)
    assert view.count('data-tier="phase"') == 4  # 4 phase blocks at the root layer
    # only v1 (4 workstreams) explodes into a workstream layer -> 4 workstream blocks
    assert view.count('data-tier="workstream"') == 4
    assert "Scripts / harness" in view  # workstream label on a sub-block


def test_when_view_workstream_tier_when_phases_flat(tmp_path):
    # <= 3 phases but > 3 workstreams -> the workstream tier fires at the TOP
    # (the "or at the top when phases <= 3" rule); phases stay flat.
    body = (
        "WI-001,A,scripts,,,done,d,\n"
        "WI-002,B,docs,,WI-001,active,d,\n"
        "WI-003,C,unattended,,WI-001,queued,d,\n"
        "WI-004,D,self-adoption,,WI-002;WI-003,queued,d,\n"
        "WI-005,E,deliverable,,WI-004,queued,d,\n"  # five workstreams, all unphased
    )
    make_repo(tmp_path, body, header=TIER_HDR)  # default SRs (no Phase) -> unphased
    assert gen(tmp_path).returncode == 0
    view = html_of(tmp_path)
    assert "Tiered roadmap: 1 phase(s), 5 workstream(s)" in view
    assert view.count('data-tier="workstream"') == 5  # one block per workstream
    assert 'data-tier="phase"' not in view  # phases stay flat


def test_when_view_below_thresholds_returns_none_flat_dag(tmp_path):
    """Implements: TC-057"""
    # <= 3 phases and <= 3 workstreams -> when_view returns None, so the caller keeps
    # the flat SVG DAG (the tiering is earned by scale). The rendered dashboard shows
    # the flat DAG with no drill layers.
    make_repo(tmp_path, SMALL_WIS)  # 2 workstreams, unphased -> 1 phase
    gt = load_script("gen_trajectory")
    ct = load_script("check_trajectory")
    wis, _ = ct.load_wis(ct.read_rows(tmp_path / ct.WI_CSV))
    assert gt.when_view(tmp_path, wis) is None
    assert gen(tmp_path).returncode == 0
    assert 'class="drill"' not in html_of(tmp_path)  # flat DAG, no tiered drill


def test_wi296_interaction_copy_matches_the_emitter_that_actually_ran(tmp_path):
    """WI-296: the When explainer must describe the emitter that RAN, not a promise
    only one of them keeps.

    Neighbourhood highlighting belongs to the FLAT emitter — the controller walks
    `.wi`/`.edge` nodes only `dag_svg` produces. The sentence used to claim it
    unconditionally, so above the `>3` rule (where the tiered drill view renders and
    those node sets are empty) the dashboard promised an interaction it did not have.

    Note what this does NOT do: the flat `.wi` path is live and is the default for a
    small/newly-scaffolded repo, so its copy — and its emitter — stay exactly as they
    were. 117-CRITIQUE read the empty `.wi` set in the meta-repo's own render as dead
    code; deleting it would have broken the When tab for every downstream adopter.
    """
    # small registry -> flat DAG -> the neighbourhood promise is TRUE and kept
    make_repo(tmp_path, SMALL_WIS)  # 2 workstreams, unphased -> 1 phase
    assert gen(tmp_path).returncode == 0
    flat = html_of(tmp_path)
    assert 'class="drill"' not in flat
    assert 'class="wi ' in flat  # the flat emitter really is the live one here
    assert "highlight its neighbourhood" in flat
    assert "Double-click</strong> a container" not in flat

    # a registry above the >3 rule -> tiered drill -> the copy describes descending
    tiered = tmp_path / "tiered"
    tiered.mkdir()
    tiered_repo(tiered, TIER_UNION_WIS)
    assert gen(tiered).returncode == 0
    drill = html_of(tiered)
    assert 'class="drill"' in drill
    assert "Double-click</strong> a container" in drill
    assert "the breadcrumb returns to any ancestor" in drill
    # the promise the tiered render cannot keep is gone
    assert "highlight its neighbourhood" not in drill


def test_when_view_is_deterministic_and_check_stable(tmp_path):
    """Implements: TC-057"""
    # Sorted inputs, no clocks -> a re-render is byte-identical and --check passes.
    tiered_repo(tmp_path, TIER_UNION_WIS)
    assert gen(tmp_path).returncode == 0
    first = (tmp_path / "PROJECT_STATE.html").read_bytes()
    again = gen(tmp_path)
    assert again.returncode == 0 and "already up to date" in again.stdout
    assert (tmp_path / "PROJECT_STATE.html").read_bytes() == first
    assert gen(tmp_path, "--check").returncode == 0


# --- SR-051 rev (WI-141): the three interface-wired / descend-a-layer contracts --


def test_when_view_seams_wire_to_block_ports(tmp_path):
    """Implements: TC-089"""
    # Each block carries an input port (left-middle) and an output port
    # (right-middle); each aggregated edge is a wire whose endpoints ATTACH to those
    # ports (Simulink-style), not free-floating text.
    tiered_repo(tmp_path, TIER_UNION_WIS)
    assert gen(tmp_path).returncode == 0
    root = _layer_with(html_of(tmp_path), 'data-tier="phase"')  # the phase layer
    out_ports = {
        round(float(cx), 1)
        for cx in re.findall(
            r'<circle class="port out(?: wire-port)?" cx="([\d.]+)"', root
        )
    }
    in_ports = {
        round(float(cx), 1)
        for cx in re.findall(
            r'<circle class="port in(?: wire-port)?" cx="([\d.]+)"', root
        )
    }
    assert out_ports and in_ports  # both port kinds render
    wire_ds = re.findall(r'<path class="wire" d="([^"]+)"', root)
    assert wire_ds  # at least one wire
    wires = []
    for d in wire_ds:
        nums = [float(v) for v in re.findall(r"-?[\d.]+", d)]
        wires.append((nums[0], nums[-2]))
    # The start attaches on the OUT port; the arrow-bearing END lands PORT_R + 2
    # px short of the IN-port center so its arrowhead clears the port ring
    # (WI-249 render fix) — still "at" the port, just outside its circle.
    gt = load_script("gen_trajectory")
    end_gap = gt.PORT_R + 2
    in_ends = {round(cx - end_gap, 1) for cx in in_ports}
    for x1, x2 in wires:  # every wire leaves an OUT port and enters an IN port
        assert round(float(x1), 1) in out_ports
        assert round(float(x2), 1) in in_ends


def test_when_view_double_click_descends_a_layer(tmp_path):
    """Implements: TC-090"""
    # A container block descends one layer on double-click (keyboard alt: Enter /
    # Space on the focused block); its data-descend names a real child layer.
    tiered_repo(tmp_path, TIER_UNION_WIS)
    assert gen(tmp_path).returncode == 0
    view = html_of(tmp_path)
    m = re.search(r'data-tier="phase" data-descend="(when-\d+)"', view)
    assert m and 'data-layer="{}"'.format(m.group(1)) in view  # target layer exists
    # focusable + labelled + a keyboard alternative to the pointer
    assert 'tabindex="0" role="button"' in view
    assert "addEventListener('dblclick'" in view
    assert "addEventListener('keydown'" in view and "e.key==='Enter'" in view


def test_when_view_breadcrumb_restores_parent(tmp_path):
    """Implements: TC-090, TC-103"""
    # The drill carries a breadcrumb whose crumb click truncates the trail back to
    # that ancestor (restoring the parent view); the root crumb is declared.
    tiered_repo(tmp_path, TIER_UNION_WIS)
    assert gen(tmp_path).returncode == 0
    view = html_of(tmp_path)
    assert '<nav class="crumbs"' in view and 'data-root-crumb="Roadmap"' in view
    assert "trail=trail.slice(0,i+1)" in view  # crumb click restores the ancestor


# --- SR-056 (WI-143): the decomposition render-polish contracts ------------------


def test_decomposition_one_arrow_per_containment_edge(tmp_path):
    """Implements: TC-057"""
    # Each descend container (a containment edge) renders EXACTLY one horizontal
    # parent->child arrow (class="cedge"), making containment explicit rather than
    # implied by the descend interaction alone.
    tiered_repo(tmp_path, TIER_UNION_WIS)
    assert gen(tmp_path).returncode == 0
    phase_layer = _layer_with(html_of(tmp_path), 'data-tier="phase"')
    containers = phase_layer.count("data-descend=")  # 4 phase containers
    assert containers == 4
    assert phase_layer.count('class="cedge"') == containers  # one arrow each, no more


def test_tier_column_honors_declared_width_bound(tmp_path):
    """Implements: TC-057, TC-088"""
    # The tier column is a declared value (MAX_TIER_COL), not an adjective: every
    # block honours it, and a content-light layer renders NARROWER than the bound
    # (right-sized, not the former uniform column).
    gt = load_script("gen_trajectory")
    assert isinstance(gt.MAX_TIER_COL, int) and gt.MAX_TIER_COL > 0
    tiered_repo(tmp_path, TIER_UNION_WIS)
    assert gen(tmp_path).returncode == 0
    widths = [
        int(w)
        for w in re.findall(
            r'<rect x="[\d.]+" y="[\d.]+" width="(\d+)" height="\d+" rx="8"',
            html_of(tmp_path),
        )
    ]
    assert widths  # blocks render
    assert all(w <= gt.MAX_TIER_COL for w in widths)  # never exceeds the bound
    assert any(w < gt.MAX_TIER_COL for w in widths)  # right-sized where content allows


def test_persistent_hover_highlight_keyed_to_last_node(tmp_path):
    """Implements: TC-057"""
    # The persistent-highlight contract: every block is keyed by a data-node id; the
    # controller records the last-hovered/focused node (data-hl) and never clears on
    # exit (no mouseleave/mouseout in the drill controller) -> no flash-on-exit.
    gt = load_script("gen_trajectory")
    assert "addEventListener('mouseover'" in gt.DRILL_SCRIPT
    assert "setAttribute('data-hl'" in gt.DRILL_SCRIPT  # keyed to the last node
    assert "mouseleave" not in gt.DRILL_SCRIPT and "mouseout" not in gt.DRILL_SCRIPT
    assert ".block.hl" in gt.DRILL_STYLE  # the persistent highlight style
    tiered_repo(tmp_path, TIER_UNION_WIS)
    assert gen(tmp_path).returncode == 0
    view = html_of(tmp_path)
    assert re.search(r'class="block[^"]*"[^>]*data-node="', view)  # blocks are keyed


def test_the_polished_decomposition_page_is_self_contained(tmp_path):
    """Implements: TC-057"""
    # The polish adds no fetch: the tiered page references no remote resource
    # and loads no script or stylesheet from outside the file.
    tiered_repo(tmp_path, TIER_UNION_WIS)
    assert gen(tmp_path).returncode == 0
    view = html_of(tmp_path)
    assert 'class="cedge"' in view and "data-hl" in view  # the polish rendered
    low = view.lower()
    assert "http://" not in low and "https://" not in low
    assert not re.search(r"<script[^>]*\ssrc=", low)
    assert not re.search(r"<link[^>]*stylesheet", low)


def test_the_freshness_check_trips_on_a_stale_polished_page(tmp_path):
    """Implements: TC-057"""
    # The polish leaves the freshness check as it was: a hand-edited arrow in
    # the committed page reads as stale output, and the check fails on it.
    tiered_repo(tmp_path, TIER_UNION_WIS)
    assert gen(tmp_path).returncode == 0
    out = tmp_path / "PROJECT_STATE.html"
    out.write_text(
        out.read_text(encoding="utf-8").replace('class="cedge"', 'class="cedge x"', 1),
        encoding="utf-8",
        newline="",
    )
    stale = gen(tmp_path, "--check")
    assert stale.returncode == 1, stale.stdout + stale.stderr
    assert "STALE" in stale.stderr


def test_a_repo_below_the_tiering_thresholds_renders_byte_identically_without_polish(
    tmp_path,
):
    """Implements: TC-057"""
    # A repository with no tiered decomposition to draw gets none of the polish:
    # its page is byte for byte the stored golden, and carries no containment
    # arrow, no persistent-highlight style and no descend container.
    make_repo(tmp_path)
    assert gen(tmp_path).returncode == 0
    page = (tmp_path / "PROJECT_STATE.html").read_bytes()
    for mark in (b'class="cedge"', b".block.hl", b"data-descend="):
        assert mark not in page, mark
    assert page == _GOLDEN_PAGE.read_bytes()


def test_drill_overviews_trace_one_nodes_incoming_and_outgoing_edges(tmp_path):
    # WI-434: an overview no longer asks the reader to decode every aggregated
    # wire with equal emphasis. Each wire names its source and destination; the
    # shared controller selects a node, dims unrelated cards, and separately
    # emphasizes prerequisites flowing in and dependents flowing out. Text and
    # arrow glyphs carry the two meanings in addition to colour.
    gt = load_script("gen_trajectory")
    tiered_repo(tmp_path, TIER_UNION_WIS)
    assert gen(tmp_path).returncode == 0
    phase_layer = _layer_with(html_of(tmp_path), 'data-tier="phase"')
    wires = re.findall(
        r'<path class="wire"[^>]*data-from="([^"]+)" data-to="([^"]+)"',
        phase_layer,
    )
    assert wires and all(source != target for source, target in wires)
    assert "selectDefault()" in gt.DRILL_SCRIPT
    assert "classList.add('trace-in')" in gt.DRILL_SCRIPT
    assert "classList.add('trace-out')" in gt.DRILL_SCRIPT
    assert "trace-muted" in gt.DRILL_SCRIPT
    assert "← Needs:" in gt.DRILL_SCRIPT and "Unlocks →" in gt.DRILL_SCRIPT
    page = html_of(tmp_path)
    assert "→ selected: prerequisites" in page
    assert "selected → dependents" in page
    assert 'aria-live="polite"' in page
    assert page.count('data-focused-trace="true"') == 1  # this fixture earns When
    assert 'data-focused-trace="true"' in gt._render_drill(
        "sw", "root", "Architecture", [("root", "<svg></svg>")]
    )
    assert 'data-focused-trace="true"' not in gt._render_drill(
        "archdrill", "root", "What", [("root", "<svg></svg>")]
    )
    assert 'data-drill="archdrill" data-focused-trace' not in page


def test_when_and_how_drills_use_bounded_orthogonal_wires_and_explicit_ports(
    tmp_path,
):
    """WI-435: selected paths must remain attributable in the rendered geometry.

    Curves produced acute cusps at lane changes, and several edges sharing one
    centre port merged before reaching the node. Drill wires are rectilinear;
    shared interfaces expose one connector circle per edge; and the focused
    direction markers are large enough to remain visible beside those circles.

    WI-450: reads a snapshot of ROOT's own inputs, not ROOT live — see the
    _real_repo_snapshot note above (a concurrent regeneration elsewhere on this
    machine could otherwise torn-read the live
    registries mid-test, observed twice).
    """
    root = _real_repo_snapshot(tmp_path)
    gt = load_script("gen_trajectory")
    _tab, sw = gt.sw_containment(root, gt.sw_modules(root))
    ct = load_script("check_trajectory")
    wis, integrity = ct.load_wis(ct.read_registry_rows(root / ct.WI_CSV))
    assert not integrity
    when = gt.when_view(root, wis)
    assert when is not None

    for panel in (sw, when):
        wires = re.findall(r'<path class="wire" d="([^"]+)"', panel)
        assert wires
        assert all(set(re.findall(r"[A-Za-z]", d)) <= {"M", "L"} for d in wires)

    # WI-450: this pin used to hardcode a component id AND its arity
    # (data-to="cmp:CMP-008", 2 ports) — WI-441's re-partition already broke it
    # once (CMP-004/3 ports -> CMP-008/2 ports), and it will re-break at every
    # future re-partition, because neither the id nor the arity is what the
    # test is actually defending. The invariant IS partition-independent: when
    # a drill view renders a component with >=2 edges sharing one side (its
    # incoming OR its outgoing ports), each edge gets its own connector circle
    # at its own distinct cy — never a collapsed centre-port (the WI-435 fix).
    # So discover a component that currently carries >=2 edges on one side
    # from the render itself, rather than re-hardcoding a second guess about
    # which id or how many.
    by_side_target = {}
    for cy, target in re.findall(
        r'<circle class="port in wire-port" cx="[^"]+" cy="([^"]+)" '
        r'data-from="[^"]+" data-to="(cmp:CMP-[^"]+)"',
        sw,
    ):
        by_side_target.setdefault(("in", target), []).append(cy)
    for cy, source in re.findall(
        r'<circle class="port out wire-port" cx="[^"]+" cy="([^"]+)" '
        r'data-from="(cmp:CMP-[^"]+)" data-to="[^"]+"',
        sw,
    ):
        by_side_target.setdefault(("out", source), []).append(cy)
    multi_edge = {k: v for k, v in by_side_target.items() if len(v) >= 2}
    assert multi_edge, (
        "no CMP-### component has >=2 edges on one side in this render, so "
        "the per-edge-connector pin is untested here — vacuity is not a pass "
        "(the meta repo always has at least one such component)"
    )
    (side, node), cys = sorted(multi_edge.items())[0]
    assert len(set(cys)) == len(cys), (
        "{} connector(s) on the {} side of {} share a cy — the edges "
        "collapsed back onto a shared centre port instead of getting one "
        "circle each (the WI-435 regression)".format(len(cys), side, node)
    )
    assert "stroke-linejoin:round" in gt.DRILL_STYLE

    marker_sizes = {
        marker: float(size)
        for marker, size in re.findall(
            r'<marker id="([^"]+-drillarrow-(?:in|out))"[^>]*markerWidth="([^"]+)"',
            sw,
        )
    }
    assert marker_sizes
    assert set(marker_sizes.values()) == {12.0}
    marker_ids = re.findall(r'<marker id="([^"]+)"', sw)
    assert len(marker_ids) == len(set(marker_ids))
    assert "marker-end:var(--arrow-in)" in gt.DRILL_STYLE
    assert "marker-end:var(--arrow-out)" in gt.DRILL_STYLE


def test_leaf_wi_block_surfaces_delivery_phase(tmp_path):
    """Implements: TC-052"""
    # OI-10 fix: the leaf work-item block's hover title carries the delivery Phase,
    # so it stays visible when the phase tier is flat but a workstream tier drills in.
    body = (
        "WI-001,A1,scripts,SR-001,,done,d,\n"
        "WI-002,A2,docs,SR-001,,done,d,\n"
        "WI-003,A3,unattended,SR-001,,done,d,\n"
        "WI-004,A4,self-adoption,SR-001,,done,d,\n"  # v1 spans 4 workstreams -> tiers
    )
    tiered_repo(tmp_path, body)  # all v1 (SR-001 Phase=v1), <=3 phases so phase flat
    assert gen(tmp_path).returncode == 0
    # the leaf work-item block's hover title carries the delivery phase (· v1)
    assert re.search(r"<title>WI-001 — [^<]*\(done\) · v1</title>", html_of(tmp_path))


# Four one-module components -> the How-SW top view exceeds the > 3 threshold.
FOUR_CMP_LLRS = """LLR-ID,SR-Refs,Title,Module,CodeSymbol,Detail,TestRefs,Status,Component
LLR-001,SR-001,A,scripts/mod_a,run,d,(see TC),Accepted,CMP-001
LLR-002,SR-001,B,scripts/mod_b,go,d,(see TC),Accepted,CMP-002
LLR-003,SR-002,C,scripts/mod_c,gen,d,(see TC),Accepted,CMP-003
LLR-004,SR-002,D,scripts/mod_d,emit,d,(see TC),Accepted,CMP-004
"""

FOUR_CMPS = (
    cmp_row("CMP-001", "Core")
    + cmp_row("CMP-002", "Two")
    + cmp_row("CMP-003", "Three")
    + cmp_row("CMP-004", "Four")
)


def test_each_component_block_descends_to_the_modules_it_contains(tmp_path):
    """Implements: TC-088"""
    # The tiering runs component -> module: descending a component's block
    # opens a layer holding exactly the modules that component contains.
    containerize(tmp_path)
    req = tmp_path / "docs" / "requirements"
    (req / "low-level-requirements.csv").write_text(FOUR_CMP_LLRS, encoding="utf-8")
    (req / "components.toml").write_text(FOUR_CMPS, encoding="utf-8")
    members = {
        "mod_a": "CMP-001",
        "mod_b": "CMP-002",
        "mod_c": "CMP-003",
        "mod_d": "CMP-004",
    }
    declare_cont(tmp_path, members)
    assert gen(tmp_path).returncode == 0
    sw = sw_section(tmp_path)
    layers = dict(
        re.findall(
            r'<div class="layer" data-layer="(sw-\d+)"[^>]*>(.*?)</div>', sw, re.S
        )
    )
    for module, component in members.items():
        target = re.search(
            r'data-descend="(sw-\d+)" data-crumb="{}"'.format(component), sw
        ).group(1)
        held = set(re.findall(r'data-node="mod:scripts/(\w+)"', layers[target]))
        assert held == {module}, (component, held)


def test_the_how_sw_top_view_states_the_declared_bound(tmp_path):
    """Implements: TC-088"""
    # The caption of the visible top level states the declared top-view bound;
    # the right-sizing rule is what holds a view within it.
    containerize(tmp_path)
    assert gen(tmp_path).returncode == 0
    ct = load_script("check_trajectory")
    assert "bounded at {} ".format(ct.TOP_VIEW_MAX) in sw_section(tmp_path)


def test_how_sw_collapses_above_component_threshold(tmp_path):
    """Implements: TC-088, TC-102, TC-038"""
    # > 3 top-level components -> the root layer holds four component blocks, each a
    # descend container (double-click / Enter to explode into its modules).
    containerize(tmp_path)
    req = tmp_path / "docs" / "requirements"
    (req / "low-level-requirements.csv").write_text(FOUR_CMP_LLRS, encoding="utf-8")
    (req / "components.toml").write_text(FOUR_CMPS, encoding="utf-8")
    declare_cont(
        tmp_path,
        {
            "mod_a": "CMP-001",
            "mod_b": "CMP-002",
            "mod_c": "CMP-003",
            "mod_d": "CMP-004",
        },
    )
    assert gen(tmp_path).returncode == 0
    sw = sw_section(tmp_path)
    assert "Top view: 4 item" in sw
    root = _sw_layer_with(sw, 'data-tier="component"')
    assert root.count('data-tier="component" data-descend=') == 4  # four descend blocks


def test_meta_tiered_when_view_smoke():
    # Over the real meta repo (4 workstreams > 3): the When view tiers into a
    # workstream block layer with work-item blocks at the bottom tier, rendered as a
    # wired drill diagram.
    ct = load_script("check_trajectory")
    gt = load_script("gen_trajectory")
    wis, integrity = ct.load_wis(ct.read_registry_rows(ROOT / ct.WI_CSV))
    assert not integrity
    view = gt.when_view(ROOT, wis)
    assert view is not None
    assert 'class="drill"' in view and 'data-tier="workstream"' in view
    assert 'data-tier="work-item"' in view  # work items are the bottom tier
    assert 'class="port in"' in view and 'class="wire"' in view  # interface-wired


def test_u3_sw_drill_has_a_legend_and_a_wired_detail_aside(tmp_path):
    # dashboard-uniformity.md U3: the How-SW drill gets the same legend + detail
    # aside its sibling When drill has (fills were explained nowhere; no aside).
    containerize(tmp_path)
    assert gen(tmp_path).returncode == 0
    sw = sw_section(tmp_path)
    assert 'class="legend"' in sw and 'id="sw-detail"' in sw
    assert "module" in sw and "external actor" in sw  # node-kind legend entries
    assert ".block[data-node]" in sw  # the detail wiring targets the sw blocks


# --- WI-306 / SR-054 T2: the What icicle earns its tiering by scale -----------
# 119-CRITIQUE MAJOR: the landing What view rendered the WHOLE spine at leaf
# scale (one unit per TC), opening as a multi-screen wall while the three wired
# tabs correctly opened at a summary layer. Capping DEPTH would not have fixed
# it - height is leaf-proportional, so stopping at the SR lane still stacks one
# unit per SR - so the summary has to be a coarser TIER: one block per SN,
# descend on click, earned above the SR-089 `>3` rule like its sibling views.

_T2_SN_HEADER = (
    "# Stakeholder Needs (SN-###)\n\n"
    "| SN-ID | Need | Why it matters | Priority | Acceptance intent |\n"
    "|---|---|---|---|---|\n"
)


def _spine_with_sns(root, n):
    """Rewrite the fixture spine to span `n` SNs, each with one SR/LLR/TC - the
    scale knob the `>3` rule turns on."""
    req = root / "docs" / "requirements"
    (req / "stakeholder-needs.md").write_text(
        _T2_SN_HEADER
        + "".join(
            "| SN-{i:03d} | Need {i}. | Matters {i}. | M | works {i}. |\n".format(i=i)
            for i in range(1, n + 1)
        ),
        encoding="utf-8",
    )
    (req / "system-requirements.csv").write_text(
        "SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,"
        "Permutations,Priority,VerificationMethod,Status\n"
        + "".join(
            'SR-{i:03d},Req {i},SN-{i:03d},"Shall {i}.",R,"ac {i}",,M,Test,'
            "Accepted\n".format(i=i)
            for i in range(1, n + 1)
        ),
        encoding="utf-8",
    )
    (req / "low-level-requirements.csv").write_text(
        "LLR-ID,SR-Refs,Title,Module,CodeSymbol,Detail,TestRefs,Status\n"
        + "".join(
            'LLR-{i:03d},SR-{i:03d},Low {i},src/m.py,f{i},"d {i}",(see TC),'
            "Accepted\n".format(i=i)
            for i in range(1, n + 1)
        ),
        encoding="utf-8",
    )
    (root / "docs" / "test" / "test-cases.csv").write_text(
        "TC-ID,Verifies,Level,Method,Tier,Parameters,Expected,Automated,"
        "Evidence,Status\n"
        + "".join(
            'TC-{i:03d},SR-{i:03d};LLR-{i:03d},Unit,m {i},Smoke,"p","e {i}",Yes,'
            "tests/t.py::t{i},Accepted\n".format(i=i)
            for i in range(1, n + 1)
        ),
        encoding="utf-8",
    )


def test_t2_what_icicle_starts_collapsed_above_the_sn_threshold(tmp_path):
    """Implements: TC-102"""
    # Above the `>3` rule the What view is a start-collapsed drill: one descend
    # block per SN in the root layer, one child layer each, and the deep TC cells
    # sit in HIDDEN child layers - not in the initially-shown root, which is the
    # wall the anchor forbids.
    make_repo(tmp_path)
    _spine_with_sns(tmp_path, 8)
    assert gen(tmp_path).returncode == 0
    text = html_of(tmp_path)
    assert 'data-drill="archdrill"' in text
    assert text.count('data-descend="archl-sn-') == 8
    assert text.count('data-layer="archl-sn-') == 8
    root_layer = text.split('data-layer="arch-root"', 1)[1].split("</div>", 1)[0]
    assert "SN-001" in root_layer
    assert "TC-001" not in root_layer  # no leaf cells in the opening view


def test_t2_small_spine_keeps_the_flat_icicle(tmp_path):
    """Implements: TC-102"""
    # At or below 3 SNs the tiering is NOT earned: the flat icicle renders, so a
    # small project never pays for a drill it cannot need - the same symmetry the
    # When and Knowledge views hold to.
    make_repo(tmp_path)
    _spine_with_sns(tmp_path, 3)
    assert gen(tmp_path).returncode == 0
    text = html_of(tmp_path)
    assert 'data-drill="archdrill"' not in text
    assert "TC-001" in text  # deep cells render inline, unhidden


# --- WI-307 / SR-054 T7 + T4: every diagram scales to fit, with a floor -------
# 119-CRITIQUE T7 and the WI-305 train critique (T7 + T4): every emitted SVG
# carried a FIXED pixel width, so at 390px all four views demanded "Scroll
# sideways to see the full view" and cut off right-side lanes, and the How graph
# clipped `CMP-002 - Generators` mid-label. A viewBox alone cannot fix that - the
# fixed width pins the rendered size. These guards hold the responsive sizing on
# EVERY emitter (the defect was per-wrapper, so a per-view test would miss a
# fourth emitter added later) and pin the legibility floor that keeps the fix
# from trading T7 for T4.

_FIT_RE = re.compile(
    r'style="width:100%;max-width:(\d+)px;min-width:(\d+)px;height:auto"'
)


def _svg_type_escapes(page):
    """Check presentation attributes, inline styles and stylesheet overrides.

    The page uses tokens for HTML type too, so rejecting all stylesheet px
    font sizes also catches inherited SVG sizes. Match shorthand sizes and
    selectors using the classes and ids actually present in SVGs.
    """
    tokens = set(re.findall(r"--(n\w+):[\d.]+px", page))
    allowed = {"var(--{})".format(token) for token in tokens}
    shorthand = re.compile(
        r"\bfont\s*:\s*(?:normal\s+|italic\s+|bold\s+|[1-9]00\s+)*"
        r"(var\(--[\w-]+\)|[\d.]+(?:px|rem|em|%)|\w+)"
    )
    escapes = []
    svg_classes = set()
    svg_ids = set()
    for svg in re.findall(r"<svg\b.*?</svg>", page, re.S):
        for classes in re.findall(r'class="([^"]*)"', svg):
            svg_classes.update(classes.split())
        svg_ids.update(re.findall(r'id="([^"]*)"', svg))
        sizes = re.findall(r"\bfont-size\s*=\s*[\"\']([^\"\']+)", svg)
        sizes += re.findall(r"font-size\s*:\s*([^;\"'}]+)", svg)
        sizes += shorthand.findall(svg)
        escapes.extend(size for size in sizes if size.strip() not in allowed)
    for css in re.findall(r"<style\b[^>]*>(.*?)</style>", page, re.S):
        escapes.extend(re.findall(r"font-size\s*:\s*[\d.]+px\b", css))
        for selector, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
            classes = set(re.findall(r"\.([\w-]+)", selector))
            ids = set(re.findall(r"#([\w-]+)", selector))
            targets_svg = (
                re.search(r"\b(?:svg|text|tspan)\b", selector)
                or (classes and classes <= svg_classes)
                or bool(ids & svg_ids)
            )
            if targets_svg:
                sizes = re.findall(r"font-size\s*:\s*([^;}]+)", body)
                sizes += shorthand.findall(body)
                escapes.extend(size for size in sizes if size.strip() not in allowed)
    return escapes


def test_t7_every_svg_text_size_uses_a_declared_node_token(tmp_path):
    documents = _every_emitter_document(tmp_path)
    fresh = [(label, page) for label, page in documents if label != "shipped"]
    seam = dict(fresh)["how-sw-flat"]
    assert '<path class="swedge"' in seam and "src/m" in seam
    for label, page in fresh:
        assert re.search(r"<svg\b", page), label
        assert not _svg_type_escapes(page), (label, _svg_type_escapes(page))


@pytest.mark.parametrize(
    "markup",
    (
        '<svg><text font-size="10">label</text></svg>',
        '<svg><text style="font-size:10px">label</text></svg>',
        '<style>.label{font-size:10px}</style><svg><text class="label"/></svg>',
        "<style>svg text{font-size:var(--body)}</style><svg><text/></svg>",
        '<svg><text style="font:10px sans-serif">label</text></svg>',
        "<style>svg text{font:10px sans-serif}</style><svg><text/></svg>",
        '<style>#label{font-size:var(--body)}</style><svg><text id="label"/></svg>',
        '<style>#label{font:10px sans-serif}</style><svg><text id="label"/></svg>',
    ),
)
def test_t7_scan_detects_attribute_inline_and_css_size_escapes(markup):
    assert _svg_type_escapes(markup), markup


def test_t4_drill_character_estimates_cover_emitted_type_tokens(tmp_path):
    make_repo(tmp_path)
    assert gen(tmp_path).returncode == 0
    tokens = dict(re.findall(r"--(n\w+):([\d.]+)px", html_of(tmp_path)))
    gt = load_script("gen_trajectory")
    # Conservative averages retain capacity; padding absorbs wider glyphs.
    for estimate, token in ((gt._BLAB_CH, "nlabel"), (gt._BSUB_CH, "nsub")):
        assert 0.65 <= estimate / float(tokens[token]) <= 0.85
    assert gt._BLAB_CH == math.ceil(0.7 * float(tokens["nlabel"]))
    assert gt._BSUB_CH == math.ceil(0.65 * float(tokens["nsub"]))


def test_t4_seam_node_labels_fit_their_rectangles(tmp_path):
    from traj_fixtures import _how_sw_flat

    _how_sw_flat(tmp_path)
    names = (
        "gen_trajectory",
        "traj_render.py",
        "abcdefghijklmnopqrs",
        "abcdefghijklmnopqrst",
    )
    (tmp_path / "docs/requirements/interfaces.toml").write_text(
        "".join(
            if_row("IF-00{}".format(i), "src/m", name, "cli")
            for i, name in enumerate(names, 1)
        ),
        encoding="utf-8",
    )
    assert gen(tmp_path).returncode == 0
    page = html_of(tmp_path)
    size = float(re.search(r"--nlabel:([\d.]+)px", page).group(1))
    per_char = math.ceil(0.65 * size)
    assert 0.65 <= per_char / size <= 0.85
    nodes = re.findall(r"<g><title>.*?</title><rect.*?</g>", page, re.S)
    assert nodes, "vacuous - no seam nodes"
    labels = []
    for node in nodes:
        width = float(re.search(r'width="([\d.]+)"', node).group(1))
        label = html.unescape(re.search(r"<text\b[^>]*>(.*?)</text>", node).group(1))
        labels.append(label)
        assert len(label) * per_char <= width - 16, (label, width, size)
    assert set(names[:3]) <= set(labels), labels
    budget = int((168 - 16) // per_char)
    assert budget == 19
    assert names[3][: budget - 1] + "…" in labels, labels


def test_t7_every_emitted_svg_scales_to_fit(tmp_path):
    """Implements: TC-121"""
    # Derived from the emitted document, not a hand list: EVERY <svg> must carry
    # the responsive style, and none may keep a bare fixed width. A new emitter
    # that forgets it fails here.
    make_repo(tmp_path)
    _spine_with_sns(tmp_path, 8)
    assert gen(tmp_path).returncode == 0
    text = html_of(tmp_path)
    svgs = re.findall(r"<svg\b[^>]*>", text)
    assert svgs, "vacuous - no svg emitted"
    missing = [t[:90] for t in svgs if "width:100%" not in t]
    assert not missing, "svg(s) without responsive sizing: {}".format(missing)
    # A fixed width with no fit style is the exact pre-fix shape.
    assert not re.findall(r'<svg viewBox="[^"]*" width="\d+"(?! style=)', text)


def test_t7_shrink_floor_keeps_labels_legible(tmp_path):
    """Implements: TC-121"""
    # Measure the emitted type at the emitted floor, not the implementation's
    # formula: the first build's sub-label was below 9px even at natural size.
    make_repo(tmp_path)
    _spine_with_sns(tmp_path, 8)
    assert gen(tmp_path).returncode == 0
    text = html_of(tmp_path)
    tokens = dict(re.findall(r"--(n\w+):([\d.]+)px", text))
    assert tokens.keys() == {"nlabel", "nsub", "nhead"}
    assert float(tokens["nlabel"]) == 12
    assert float(tokens["nsub"]) == 10.5
    assert all(float(size) >= 9 for size in tokens.values()), tokens
    pairs = _FIT_RE.findall(text)
    assert pairs, "vacuous - no responsive svg found"
    for natural, floor in pairs:
        natural, floor = int(natural), int(floor)
        assert 0 < floor <= natural, (natural, floor)
        rendered = [float(size) * floor / natural for size in tokens.values()]
        assert min(rendered) >= 9, (tokens, natural, floor, rendered)
        # Whole-pixel rounding may add less than one pixel of width. Removing
        # that pixel must cross the floor, so fixed natural widths cannot pass.
        assert min(float(size) * (floor - 1) / natural for size in tokens.values()) < 9


def test_t7_node_type_tokens_are_the_one_declared_type_table(tmp_path):
    """The node type tokens the page emits are the one declared type table,
    headlines included: 12 px labels, 10.5 px sub-labels and 13 px headlines.

    Implements: TC-121
    """
    gt = load_script("gen_trajectory")
    make_repo(tmp_path)
    _spine_with_sns(tmp_path, 8)
    assert gen(tmp_path).returncode == 0
    emitted = {
        k: float(v) for k, v in re.findall(r"--(n\w+):([\d.]+)px", html_of(tmp_path))
    }
    assert emitted == {k: float(v) for k, v in gt.NODE_TYPE_PX.items()}
    assert emitted == {"nlabel": 12, "nsub": 10.5, "nhead": 13}


_HSCROLL_REGION = re.compile(r'class="(?:view|tablescroll)"')
_CUE_LEAD = re.compile(r'<p class="scrollcue"[^>]*>[^<]+</p>\s*\Z')


def _enclosing_scroll_region(markup, at):
    """The offset of the innermost horizontal-scroll region `<div>` still open
    at `at`, or None when no such region encloses it."""
    stack = []
    for tag in re.finditer(r"<div\b([^>]*)>|</div>", markup[:at]):
        if tag.group(1) is None:
            stack = stack[:-1]
        else:
            stack.append((tag.start(), tag.group(1)))
    regions = [start for start, attrs in stack if _HSCROLL_REGION.search(attrs)]
    return regions[-1] if regions else None


def test_t7_every_svg_scrolls_in_a_region_led_by_the_scroll_cue(tmp_path):
    """T7's remainder: a view wider than its container at its minimum width
    scrolls horizontally with its cue. Across every emitter document, each
    emitted svg sits inside a region the stylesheet lets scroll, that region is
    led directly by the scroll cue, and the page reveals the cue when the region
    actually overflows.

    Implements: TC-121
    """
    swept = 0
    for label, page in _every_emitter_document(tmp_path):
        assert ".view { overflow:auto;" in page, label
        assert ".tablescroll { overflow:auto; }" in page, label
        assert ".scrollcue.cued { display:block; }" in page, label
        assert "cue.classList.toggle('cued', over)" in page, label
        markup = re.sub(r"<script\b.*?</script>", "", page, flags=re.S)
        for svg in re.finditer(r"<svg\s", markup):
            region = _enclosing_scroll_region(markup, svg.start())
            assert region is not None, (label, markup[svg.start() : svg.start() + 120])
            lead = markup[max(0, region - 300) : region]
            assert _CUE_LEAD.search(lead), (label, lead[-160:])
            swept += 1
    assert swept, "vacuous - no svg emitted anywhere in the sweep"


# --- WI-318 / SR-054 T4: no label ink outside the block it belongs to ---------
# 121-CRITIQUE MAJOR: the What/Architecture root layer drew each SN's whole need
# as the block's sub-label, unwrapped — one centred line that began outside the
# left edge of its box and ran past the right one, at 390px AND at 1680px, so the
# text was unreadable AS a label and broke the box too. `_tier_col_width` cannot
# absorb it: it clamps at MAX_TIER_COL, so a 400-character need asks for a 2000px
# column and gets 172.
#
# The binding is the T4 anchor's mechanizable floor, stated geometrically and
# swept over the EMITTED document: every `<tspan>` a drill block renders must fit
# inside that block's own rect, horizontally and vertically. Deliberately not a
# per-view assertion — the defect lives in the one shared label emitter that feeds
# four views, so a fifth view added later is covered without touching this test.
_BLOCK_RE = re.compile(r'<g class="block\b.*?</g>', re.S)

_BRECT_RE = re.compile(
    r'<rect x="([-\d.]+)" y="([-\d.]+)" width="([\d.]+)" height="([\d.]+)"'
)

_BTEXT_RE = re.compile(r'<text x="[-\d.]+" y="([-\d.]+)"[^>]*>(.*?)</text>', re.S)

_BSPAN_RE = re.compile(
    r'<tspan x="([-\d.]+)" dy="([-\d.]+)" class="(blab|bsub)">([^<]*)</tspan>'
)

# Conservative vertical glyph extents as a fraction of the declared font size:
# enough of an over-estimate that a real render cannot exceed them.
_ASCENT, _DESCENT = 0.8, 0.25


def _label_boxes(html_text):
    """Every drill-block label line as (block, class, text, ink-rect, block-rect),
    measured from the emitted markup with the emitter's own declared per-character
    widths and the font sizes the emitted CSS declares."""
    gt = load_script("gen_trajectory")
    size = {
        cls: float(re.search(r"--{}:([\d.]+)px".format(var), html_text).group(1))
        for cls, var in (("blab", "nlabel"), ("bsub", "nsub"))
    }
    per_char = {"blab": gt._BLAB_CH, "bsub": gt._BSUB_CH}
    out = []
    for block in _BLOCK_RE.findall(html_text):
        rect = _BRECT_RE.search(block)
        text = _BTEXT_RE.search(block)
        if not rect or not text:
            continue
        rx, ry, rw, rh = (float(v) for v in rect.groups())
        baseline = float(text.group(1))
        node = re.search(r'data-node="([^"]*)"', block)
        for x, dy, cls, raw in _BSPAN_RE.findall(text.group(2)):
            baseline += float(dy)
            # Entities are ONE glyph: measuring `&#x27;` as six characters would
            # invent overflow on every apostrophe.
            width = len(html.unescape(raw)) * per_char[cls]
            cx = float(x)
            out.append(
                (
                    node.group(1) if node else "?",
                    cls,
                    raw,
                    (
                        cx - width / 2,
                        baseline - size[cls] * _ASCENT,
                        cx + width / 2,
                        baseline + size[cls] * _DESCENT,
                    ),
                    (rx, ry, rx + rw, ry + rh),
                )
            )
    return out


_LONG_NEED = (  # the real SN-001, the row the critic read at 390px and 1680px
    "A team can drop the kit into a new or existing repo and get a working "
    "gated, requirement-traced process without hand-building the tooling."
)


def _spine_with_a_long_need(root, n=8):
    """The tiered spine fixture with ONE realistic sentence-length need, so the
    sweep below is exercised against the shape that actually overflowed."""
    _spine_with_sns(root, n)
    sn = root / "docs" / "requirements" / "stakeholder-needs.md"
    sn.write_text(
        sn.read_text(encoding="utf-8").replace("| Need 1. |", "| " + _LONG_NEED + " |"),
        encoding="utf-8",
    )


def test_t4_no_block_label_renders_outside_its_own_box(tmp_path):
    """Implements: TC-124"""
    make_repo(tmp_path)
    _spine_with_a_long_need(tmp_path)
    assert gen(tmp_path).returncode == 0
    boxes = _label_boxes(html_of(tmp_path))
    assert boxes, "vacuous - no drill block labels emitted"
    # Non-vacuity with teeth: the sentence-length need must actually be in there,
    # or this sweep proves nothing about the defect it was written for.
    assert any(_LONG_NEED.split()[0] in raw for _n, _c, raw, _i, _b in boxes)
    outside = [
        (node, cls, raw, ink, box)
        for node, cls, raw, ink, box in boxes
        if ink[0] < box[0] or ink[1] < box[1] or ink[2] > box[2] or ink[3] > box[3]
    ]
    assert not outside, "label ink outside its block: {}".format(outside[:4])


def test_t4_a_sentence_length_sub_label_wraps_and_ellipsizes(tmp_path):
    """Implements: TC-124"""
    # The fix path itself: too long for one line -> a second line, then an
    # ellipsis. (The full string keeps its home in the block's data-summary and
    # in the page's detail data.)
    make_repo(tmp_path)
    _spine_with_a_long_need(tmp_path)
    assert gen(tmp_path).returncode == 0
    text = html_of(tmp_path)
    block = next(
        b for b in _BLOCK_RE.findall(text) if 'data-node="SN-001"' in b and "…" in b
    )
    subs = re.findall(r'class="bsub">([^<]*)</tspan>', block)
    assert len(subs) == 2, subs
    assert subs[0] and not subs[0].endswith("…")  # broke on a word, not mid-word
    assert subs[1].endswith("…")
    assert _LONG_NEED.startswith(html.unescape(subs[0]))
    assert _LONG_NEED in text  # the whole need still reads, via its summary


def test_t4_a_truncated_block_keeps_the_whole_need_in_its_summary(tmp_path):
    """T4's reveal for a truncated drill sub-label: the block whose sub-label
    ends in an ellipsis carries the whole need, unescaped, in its summary
    attribute (the detail panel's source), and the page's detail data carries
    it too.

    Implements: TC-124
    """
    make_repo(tmp_path)
    _spine_with_a_long_need(tmp_path)
    assert gen(tmp_path).returncode == 0
    page = html_of(tmp_path)
    block = next(
        b for b in _BLOCK_RE.findall(page) if 'data-node="SN-001"' in b and "…" in b
    )
    summary = re.search(r'data-summary="([^"]*)"', block)
    assert summary and html.unescape(summary.group(1)) == _LONG_NEED, block[:300]
    detail = _need_details(page)["SN-001"]
    assert _LONG_NEED in {html.unescape(detail[k] or "") for k in ("title", "body")}, (
        detail
    )


def test_t4_a_short_sub_label_keeps_the_two_line_grid(tmp_path):
    """Implements: TC-124"""
    # The wrap is earned by length, not applied to everything: a sub that already
    # fits renders on the untouched two-line grid.
    make_repo(tmp_path)
    _spine_with_sns(tmp_path, 8)
    assert gen(tmp_path).returncode == 0
    block = next(
        b for b in _BLOCK_RE.findall(html_of(tmp_path)) if 'data-node="SN-002"' in b
    )
    assert 'dy="-2" class="blab"' in block and 'dy="13" class="bsub"' in block
    assert len(re.findall(r'class="bsub"', block)) == 1


def test_fit_lines_breaks_on_words_then_ellipsizes():
    """Implements: TC-124"""
    gt = load_script("gen_trajectory")
    assert gt._fit_lines("", 10, 2) == []
    assert gt._fit_lines("short", 10, 2) == ["short"]  # untouched when it fits
    assert gt._fit_lines("one two three", 8, 2) == ["one two", "three"]
    # More text than the budget holds: the last line ends in an ellipsis and no
    # line exceeds the budget.
    got = gt._fit_lines("aa bb cc dd ee ff gg", 8, 2)
    assert got == ["aa bb cc", "dd ee f…"], got
    assert all(len(line) <= 8 for line in got)
    # A single word longer than the budget is cut, never allowed to run past.
    assert gt._fit_lines("supercalifragilistic", 8, 2) == ["supercal", "ifragil…"]


# --- TC-251: the per-need assumption view (SR-218, LLR-258) -----------------
# For each stakeholder need the spine view's detail panel lists the
# assumptions its requirements rely on, each once, with its status, its
# validity, its falsifier, the cases that can falsify it and the requirements
# citing it; a need answered only by coincident requirements says so, an
# unclassified requirement shows as the gap, and a falsified premise is marked
# in words as well as in color. No evidence level is shown: an assumption
# carries none (operator ruling 2026-10-02).

_GOLDEN_PAGE = ROOT / "tests" / "golden" / "dashboard-no-assumptions.html"

_VIEW_NEEDS = """[need.SN-001]
status = "Accepted"
need = "Runs are trustworthy."
why = "A wrong verdict is acted on."
priority = "M"
acceptance = "Every verdict is right."

[need.SN-002]
status = "Accepted"
need = "The page loads."
why = "No page, no reading."
priority = "M"
acceptance = "It loads."

[need.SN-003]
status = "Accepted"
need = "Reports reach the operator."
why = "An unread report changes nothing."
priority = "S"
acceptance = "The operator reads it."
"""


def _view_sr(sid, need, da_refs=(), coincident="", delivered_with=()):
    cells = [
        "[requirement.{}]".format(sid),
        'title = "{} title"'.format(sid),
        'sn_refs = ["{}"]'.format(need),
        'requirement = "The system shall do {}."'.format(sid),
        'rationale = "why"',
        'acceptance_criteria = "ac"',
        'priority = "M"',
        'verification_method = "Test"',
        'status = "Accepted"',
    ]
    if da_refs:
        cells.append("da_refs = [{}]".format(", ".join('"%s"' % d for d in da_refs)))
    if coincident:
        cells.append('coincident = "{}"'.format(coincident))
    if delivered_with:
        cells.append(
            "delivered_with = [{}]".format(
                ", ".join('"%s"' % sibling for sibling in delivered_with)
            )
        )
    return "\n".join(cells) + "\n\n"


_VIEW_SRS = (
    _view_sr("SR-001", "SN-001", ("DA-001", "DA-002"))
    + _view_sr("SR-002", "SN-001", ("DA-001",))
    + _view_sr("SR-003", "SN-002", coincident="The page is its own outcome.")
    + _view_sr("SR-004", "SN-002", coincident="Loading is the outcome.")
    + _view_sr("SR-005", "SN-003")
    + _view_sr("SR-006", "SN-003", ("DA-003",))
    + _view_sr("SR-007", "SN-003", delivered_with=("SR-006",))
)

_VIEW_TCS = """[test.TC-010]
verifies = ["SR-001"]
level = "System"
method = "watch a week of runs"
tier = "Full"
expected = "every verdict right"
automated = "No"
status = "Accepted"
assumption_refs = ["DA-001"]
max_age = 30
sampling = "monitored"
"""

_VIEW_FRAME = """[entity.EXT-001]
name = "Owner"
class = "operational"
description = "The operator."
status = "Accepted"

[boundary.B-01]
entity = "EXT-001"
direction = "out"
carries = "the verdict"
status = "Accepted"
"""


def _view_da(did, standing, text, falsifier=""):
    return (
        '[assumption.{}]\neffect_at = ["B-01"]\nassumption = "{}"\n'
        'holds_when = "always"\nobstacle = "never"\nstatus = "Accepted"\n'
        'standing = "{}"\n{}\n'.format(
            did,
            text,
            standing,
            'falsifier = "{}"\n'.format(falsifier) if falsifier else "",
        )
    )


_VIEW_DAS = (
    _view_da(
        "DA-001",
        "active",
        "The verdict reaches the operator intact.",
        "A verdict the operator read differently from the run.",
    )
    + _view_da("DA-002", "falsified", "The operator reads every verdict.")
    + _view_da("DA-003", "active", "Reports are opened within a day.")
)

_VIEW_RECORD = {
    "tc": "TC-010",
    "outcome": "pass",
    "observed_at": "2026-09-01T00:00:00Z",
    "provenance": "the operator",
    "expires": "2099-01-01T00:00:00Z",
    "judged": "",
}


def _view_repo(root):
    """`make_repo`'s work items and README over a TOML spine with three needs:
    SN-001 relies on DA-001 (through two requirements, with a current passing
    observation of TC-010 on record, which shows no level) and DA-002
    (falsified); SN-002 is answered only by coincident requirements; SN-003
    has an unclassified requirement beside one relying on DA-003, which no
    case names."""
    make_repo(root)
    req = root / "docs" / "requirements"
    for stale in (
        req / "stakeholder-needs.md",
        req / "system-requirements.csv",
        req / "low-level-requirements.csv",
        root / "docs" / "test" / "test-cases.csv",
    ):
        stale.unlink()
    from kitlib import observation as obs_mod

    files = {
        req / "stakeholder-needs.toml": _VIEW_NEEDS,
        req / "system-requirements.toml": _VIEW_SRS,
        req / "low-level-requirements.toml": "",
        req / "external.toml": _VIEW_FRAME,
        req / "assumptions.toml": _VIEW_DAS,
        root / "docs" / "test" / "test-cases.toml": _VIEW_TCS,
        root
        / obs_mod.OBSERVATIONS_DIR
        / obs_mod.record_name("TC-010", _VIEW_RECORD["observed_at"]): obs_mod.render(
            _VIEW_RECORD
        ),
    }
    for path, text in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    return root


def _need_details(page):
    """The spine view's detail records, read back out of the page's script."""
    import json

    start = page.index("const archDetails = ") + len("const archDetails = ")
    details, _end = json.JSONDecoder().raw_decode(page, start)
    return details


def _unstyled_text(markup):
    """The words a reader gets with every style removed: no `<style>` block,
    no `style` or `class` attribute, then no tags at all."""
    markup = re.sub(r"<style\b.*?</style>", "", markup, flags=re.S)
    markup = re.sub(r'\s(?:style|class)="[^"]*"', "", markup)
    return html.unescape(re.sub(r"<[^>]+>", " ", markup))


def test_need_assumptions_derives_each_need_s_premises_once(tmp_path):
    view = load_script("traj_parse").need_assumptions(_view_repo(tmp_path))
    first = view["SN-001"]
    assert [a["id"] for a in first["assumptions"]] == ["DA-001", "DA-002"]
    da1, da2 = first["assumptions"]
    assert da1["citing"] == ["SR-001", "SR-002"]
    assert (da1["status"], da1["standing"]) == ("Accepted", "active")
    assert da1["falsifier"] == "A verdict the operator read differently from the run."
    assert da1["cases"] == ["TC-010"]
    assert (da2["standing"], da2["falsifier"], da2["cases"]) == ("falsified", "", [])
    assert "level" not in da1 and "level" not in da2
    assert view["SN-002"]["coincident"] and not view["SN-002"]["assumptions"]
    third = view["SN-003"]
    assert third["unclassified"] == ["SR-005"]
    assert third["joint"] == [{"id": "SR-007", "with": ["SR-006"]}]
    assert [a["id"] for a in third["assumptions"]] == ["DA-003"]


def test_each_need_s_detail_lists_its_assumptions_with_their_standing(tmp_path):
    root = _view_repo(tmp_path)
    proc = gen(root)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    details = _need_details(html_of(root))
    first = _unstyled_text(details["SN-001"]["assumptions"])
    # Every assumption the need's requirements cite, once, with its status,
    # its standing, its falsifier, the cases that can falsify it and the
    # requirements citing it.
    assert first.count("DA-001") == 1 and first.count("DA-002") == 1
    for needle in (
        "status: Accepted",
        "active",
        "A verdict the operator read differently from the run.",
        "can be falsified by: TC-010",
        "SR-001",
        "SR-002",
        "falsified",
        "falsifier: (none declared)",
    ):
        assert needle in first, needle
    # A falsified premise is labelled in words, not only by color.
    assert "FALSIFIED" in first
    second = _unstyled_text(details["SN-002"]["assumptions"])
    assert "coincident" in second
    third = _unstyled_text(details["SN-003"]["assumptions"])
    assert "SR-005" in third and "unclassified" in third
    assert "SR-007" in third and "jointly with SR-006" in third
    # No premise is labelled for lacking evidence, and no level is shown.
    assert "DA-003" in third and "can be falsified by: no test case" in third
    for text in (first, third):
        for absent in ("EVIDENCE", "evidence", "monitored", "specified", "assumed"):
            assert absent not in text, (absent, text)


def test_with_no_assumptions_registry_the_page_is_byte_identical_to_the_golden(
    tmp_path,
):
    """The stored golden was generated by the code before the view existed.
    With no assumptions registry, and with the template's example rows only,
    the page is byte for byte that golden.

    Regenerate the golden (only when a change to the page's output is intended
    and reviewed) with:
    UPDATE_PAGE_GOLDEN=1 python -m pytest tests/test_traj_views.py"""
    import os

    template = (
        ROOT / "project-trajectory" / "registries" / "assumptions.template.toml"
    ).read_text(encoding="utf-8")
    for label, assumptions in (("none", None), ("template", template)):
        root = tmp_path / label
        root.mkdir()
        make_repo(root)
        if assumptions is not None:
            (root / "docs" / "requirements" / "assumptions.toml").write_text(
                assumptions, encoding="utf-8", newline="\n"
            )
        proc = gen(root)
        assert proc.returncode == 0, proc.stdout + proc.stderr
        page = (root / "PROJECT_STATE.html").read_bytes()
        if os.environ.get("UPDATE_PAGE_GOLDEN") and label == "none":
            _GOLDEN_PAGE.write_bytes(page)
        assert page == _GOLDEN_PAGE.read_bytes(), label


def test_a_needs_assumptions_come_in_the_order_its_requirements_first_cite_them(
    tmp_path,
):
    """Implements: TC-251"""
    # WI-1025: the per-need view body's clause, moved to LLR-258. SR-001 cites
    # DA-002 before DA-001, so the first-cited order is not the ids' order.
    root = _view_repo(tmp_path)
    srs = _VIEW_SRS.replace(
        _view_sr("SR-001", "SN-001", ("DA-001", "DA-002")),
        _view_sr("SR-001", "SN-001", ("DA-002", "DA-001")),
    )
    assert srs != _VIEW_SRS
    (root / "docs" / "requirements" / "system-requirements.toml").write_text(
        srs, encoding="utf-8", newline="\n"
    )
    view = load_script("traj_parse").need_assumptions(root)
    assert [a["id"] for a in view["SN-001"]["assumptions"]] == ["DA-002", "DA-001"]


def test_a_falsified_assumption_keeps_its_colour_beside_its_label(tmp_path):
    """Implements: TC-251"""
    # WI-1025: LLR-258's "a falsified assumption carries a text label as well
    # as its colour", the colour half. In SN-001's block the falsified DA-002's
    # label sits in the flag element the page's style colours with the danger
    # token, and the active DA-001 carries no flag at all.
    from rendering import traj_views

    by_need = load_script("traj_parse").need_assumptions(_view_repo(tmp_path))
    details = {"SN-001": {}}
    style, _script = traj_views.need_assumption_hooks(details, by_need)
    items = {
        item.split("</strong>", 1)[0]: item
        for item in details["SN-001"]["assumptions"].split("<li><strong>")[1:]
    }
    assert '<strong class="da-flag">FALSIFIED</strong>' in items["DA-002"]
    assert "da-flag" not in items["DA-001"] and "FALSIFIED" not in items["DA-001"]
    (rule,) = re.findall(r"\.da-flag\{([^}]*)\}", style)
    assert "color:var(--danger)" in rule, style
