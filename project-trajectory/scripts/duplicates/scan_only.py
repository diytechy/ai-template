"""The duplicate finder's rule-scan-only readers (WI-1153): files scanned
for rule fingerprints that hold no units.

  * `.psd1` — a PowerShell data file, its comments blanked by the PowerShell
    scanner (`ps_scan`), so it needs no `pwsh`;
  * `.cmd` and `.bat` — Windows launchers, a `REM` line or a `::` line
    blanked (leading blanks and a leading `@` allowed before either).

Implements: SR-182, LLR-677

Component: CMP-007
"""

import re

from duplicates import ps_scan
from duplicates.token_units import split_lines
from duplicates.units import Reader

_LAUNCHER_COMMENT = re.compile(
    r"^[ \t]*@?[ \t]*(?:rem(?:[ \t].*)?|::.*)$", re.IGNORECASE
)


class _ScanOnly(Reader):
    def read(self, rel, text):
        return []


class DataFileReader(_ScanOnly):
    family = "powershell"
    extensions = (".psd1",)

    def blank(self, text):
        return ps_scan.blank(text)


class LauncherReader(_ScanOnly):
    family = "launcher"
    extensions = (".cmd", ".bat")

    def blank(self, text):
        lines = split_lines(text)
        return "\n".join(
            " " * len(line) if _LAUNCHER_COMMENT.match(line) else line for line in lines
        )


DATA_FILE = DataFileReader()
LAUNCHER = LauncherReader()
