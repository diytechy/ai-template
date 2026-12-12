"""The three-chain project the amendment-context suite reads (WI-1149).

Three accepted requirements on the TOML carrier, written with
`routed_link_fixtures`' writers and recorded in a first acceptance copy:

  * SR-001 names needs SN-001 and SN-002. Its chain holds LLR-001, a parent
    design row; LLR-002, its child; LLR-006, a second top-level row; TC-001
    verifying LLR-001; and TC-002 verifying the child.
  * SR-002 names SN-001. Its chain holds LLR-003, TC-003 verifying it, TC-004
    verifying LLR-003 and SR-003, and TC-006, Drafted, verifying LLR-003.
  * SR-003 names SN-001. Its chain holds LLR-004, LLR-005, TC-004, TC-005
    verifying LLR-004, and TC-007, Drafted, verifying LLR-004.

SN-003 is named by no requirement; the assumptions registry holds DA-001 and
SUR-001. The dial releases the spine tiers, so a first acceptance may judge
a Drafted case. `build` records the project, then moves the accepted cell
`MOVES` names for each id asked, removes the rows asked, and pads LLR-006's
detail by a given number of characters (written before the record, so the
padded row reads as accepted); LLR-005's move adds an adjudicated link. No `test_` prefix, so it is never collected.
"""

import routed_link_fixtures as fx
from conftest import set_process_key

from kitlib import spine  # noqa: E402  (scripts/ is on the path)

SR_REL, LLR_REL, TC_REL = fx.SR_REL, fx.LLR_REL, fx.TC_REL
SN_REL = fx.SN_REL
DA_REL = "docs/requirements/assumptions.toml"


def _sr(n, needs):
    return dict(fx._sr(n), sn_refs=list(needs))


def _llr(n, sr=None, parent=None):
    row = {
        "title": "Design {}".format(n),
        "detail": "Design row {} adds.".format(n),
        "status": "Accepted",
        "phase": 1,
    }
    if parent:
        return dict({"parent": parent}, **row)
    return dict({"sr_refs": [sr]}, **row)


def _tc(n, verifies, status="Accepted"):
    return dict(fx._tc(n), verifies=list(verifies), status=status)


def base_rows():
    """`{registry: {id: cells}}` of the three chains of the module docstring."""
    return {
        SR_REL: {
            "SR-001": _sr(1, ["SN-001", "SN-002"]),
            "SR-002": _sr(2, ["SN-001"]),
            "SR-003": _sr(3, ["SN-001"]),
        },
        LLR_REL: {
            "LLR-001": _llr(1, sr="SR-001"),
            "LLR-002": _llr(2, parent="LLR-001"),
            "LLR-003": _llr(3, sr="SR-002"),
            "LLR-004": _llr(4, sr="SR-003"),
            "LLR-005": _llr(5, sr="SR-003"),
            "LLR-006": _llr(6, sr="SR-001"),
        },
        TC_REL: {
            "TC-001": _tc(1, ["LLR-001"]),
            "TC-002": _tc(2, ["LLR-002"]),
            "TC-003": _tc(3, ["LLR-003"]),
            "TC-004": _tc(4, ["LLR-003", "SR-003"]),
            "TC-005": _tc(5, ["LLR-004"]),
            "TC-006": _tc(6, ["LLR-003"], status="Drafted"),
            "TC-007": _tc(7, ["LLR-004"], status="Drafted"),
        },
    }


NEEDS = {
    "SN-001": "A user is served one.",
    "SN-002": "A user is served two.",
    "SN-003": "A user is served three.",
}
_ASSUMPTIONS = (
    "[assumption.DA-001]\n"
    'effect_at = ["B-001"]\n'
    'assumption = "{}"\n'
    'holds_when = "always"\n'
    'obstacle = "never"\n'
    'status = "Accepted"\n'
    "\n[surrogate.SUR-001]\n"
    'name = "the stand-in"\n'
    'emulates = ["EXT-001"]\n'
    'description = "{}"\n'
    'status = "Accepted"\n'
)


def _write_text(root, rel, text):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def write_needs(root, needs):
    """The needs registry, one accepted need per `{id: statement}`."""
    _write_text(
        root,
        SN_REL,
        "".join(
            "[need.{}]\n{}\n".format(
                rid,
                spine.toml_fields(
                    [
                        ("status", "Accepted"),
                        ("need", text),
                        ("why", "why"),
                        ("priority", "M"),
                        ("acceptance", "ac"),
                    ]
                ),
            )
            for rid, text in needs.items()
        ),
    )


def write_assumptions(root, assumption="it holds", description="old stand-in"):
    """The assumptions registry: DA-001 and SUR-001."""
    _write_text(root, DA_REL, _ASSUMPTIONS.format(assumption, description))


# The cell each id's move changes, after the record: `(registry, key,
# value)`, an accepted cell, or for LLR-005 an adjudicated link; a need and
# the two assumption rows are moved by `build`.
MOVES = {
    "SR-001": (SR_REL, "requirement", "The system shall do thing 1 twice."),
    "SR-002": (SR_REL, "requirement", "The system shall do thing 2 twice."),
    "LLR-001": (LLR_REL, "detail", "Design row 1 now rounds."),
    "LLR-002": (LLR_REL, "detail", "Design row 2 now rounds."),
    "LLR-003": (LLR_REL, "detail", "Design row 3 now rounds."),
    "LLR-004": (LLR_REL, "detail", "Design row 4 now rounds."),
    "LLR-005": (LLR_REL, "constrains", ["IF-001"]),
    "LLR-006": (LLR_REL, "detail", "Design row 6 now rounds."),
    "TC-002": (TC_REL, "expected", "case 2 passes twice"),
    "TC-004": (TC_REL, "expected", "case 4 passes twice"),
    "TC-005": (TC_REL, "expected", "case 5 passes twice"),
}
MOVED_NEED = "{} Now twice."
PAD_ROW = "LLR-006"


def build(root, moved=(), removed=(), pad=0, forge=None):
    """The project under `root`, recorded, then each id of `moved` moved
    (`MOVES`, or a need's or assumption's statement) and each id of
    `removed` deleted from its live registry; `pad` characters (two or
    more: a space, then letters) are appended to LLR-006's detail before the
    record, and `forge`, a `(row id, line)`,
    appends a line to that row's detail before it too. Returns `root`."""
    set_process_key(root, "authority", "operator_accepts_through", "DevStg-Needs")
    rows = base_rows()
    if pad:
        rows[LLR_REL][PAD_ROW]["detail"] += " " + "p" * (pad - 1)
    if forge:
        rows[LLR_REL][forge[0]]["detail"] += "\n" + forge[1]
    fx.write(root, rows)
    write_needs(root, NEEDS)
    write_assumptions(root)
    fx.snap.copy_live(root, seed=True)
    for rid in moved:
        if rid in MOVES:
            rel, key, value = MOVES[rid]
            rows[rel][rid][key] = value
    for rid in removed:
        for table in rows.values():
            table.pop(rid, None)
    fx.write(root, rows)
    needs = {
        rid: MOVED_NEED.format(text) if rid in moved else text
        for rid, text in NEEDS.items()
    }
    write_needs(root, needs)
    write_assumptions(
        root,
        "it holds, mostly" if "DA-001" in moved else "it holds",
        "new stand-in" if "SUR-001" in moved else "old stand-in",
    )
    return root
