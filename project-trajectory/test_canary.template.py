"""The starter canary: the scaffold's own declarations are where it reads them.

tests/canary.txt lists this test so a fresh scaffold's iterate checks
(scripts/iterate_checks.py) have a canary set from the first commit. Replace
it with one end-to-end happy path per capability as the product grows, and
keep each listed test marked `canary`.
"""

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.smoke
@pytest.mark.canary
def test_canary_scaffold_alive():
    assert (ROOT / "docs" / "stack.ini").is_file()
    assert (ROOT / "tests" / "canary.txt").is_file()
