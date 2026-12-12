"""The duplicate finder's reader registry (WI-1152, WI-1153): which language
reads which file. A file no reader claims is not read.

| Family | Extensions | Reader |
|---|---|---|
| python | `.py`, `.pyw` | `python_reader` |
| powershell | `.ps1`, `.psm1` | `ps_reader` (through `pwsh`) |
| js | `.js`, `.mjs`, `.cjs`, `.jsx`, `.ts`, `.tsx`, `.mts`, `.cts` | `brace_reader` |
| csharp | `.cs` | `brace_reader` |
| java | `.java` | `brace_reader` |
| kotlin | `.kt`, `.kts` | `brace_reader` |
| go | `.go` | `brace_reader` |
| rust | `.rs` | `brace_reader` |
| c | `.c`, `.h`, `.cc`, `.cpp`, `.cxx`, `.hpp` | `brace_reader` |
| shell | `.sh`, `.bash` | `shell_reader` |
| rule scan only | `.psd1`, `.cmd`, `.bat` | `scan_only` |

Implements: SR-182, LLR-709, LLR-679

Component: CMP-007
"""

from duplicates import brace_reader, ps_reader, python_reader, scan_only, shell_reader

READERS = (
    python_reader.READER,
    ps_reader.READER,
    *brace_reader.READERS,
    shell_reader.READER,
    scan_only.DATA_FILE,
    scan_only.LAUNCHER,
)


def reader_for(rel):
    """The reader whose extensions claim `rel`, or None."""
    lowered = rel.lower()
    for reader in READERS:
        if lowered.endswith(reader.extensions):
            return reader
    return None
