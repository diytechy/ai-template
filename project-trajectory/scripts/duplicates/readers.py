"""The duplicate finder's reader registry (WI-1152): which language reads
which file. A file no reader claims is not read. WI-1153 adds its readers
here, one line each, and touches no mode.

Implements: SR-182, LLR-709

Component: CMP-007
"""

from duplicates import python_reader

READERS = (python_reader.READER,)


def reader_for(rel):
    """The reader whose extensions claim `rel`, or None."""
    lowered = rel.lower()
    for reader in READERS:
        if lowered.endswith(reader.extensions):
            return reader
    return None
