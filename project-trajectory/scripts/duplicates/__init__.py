"""The duplicate finder's package (WI-1152): the parts `check_duplicates.py`
composes, one theme per module, the shape `rendering/` has for the dashboard.

  * `units`         — the unit record and the language-reader seam
  * `readers`       — which reader reads which extension (the family table)
  * `python_reader` — the Python reader (WI-1152)
  * `token_units`   — one unit from a token span, for the readers below
  * `brace_lex`, `brace_units`, `brace_reader` — the brace languages (WI-1153)
  * `shell_reader`  — shell (WI-1153)
  * `ps_reader`, `ps_helper.ps1`, `ps_scan` — PowerShell, through `pwsh`,
                      and its comment scanner in Python (WI-1153)
  * `scan_only`     — `.psd1`, `.cmd` and `.bat`: rule scan only (WI-1153)
  * `join`          — the exact weighted-Jaccard self-join
  * `modes`         — the identical, similar and behaviour modes, the filters
  * `declared`      — reading the rules and reviewed files
  * `suppress`      — applying the reviewed file
  * `rules`         — the rule mode and the code map
  * `scope`         — the tree, the test tag and `--changed-since`
  * `report`        — the renderings and the census

Stdlib only; it imports `kitlib` and nothing else of `scripts/`, and nothing
in `kitlib` imports it. `pwsh` is an optional system tool the PowerShell
reader runs when present (`docs/dependencies.md`).

Component: CMP-007
"""
