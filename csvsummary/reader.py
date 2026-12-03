"""CSV loading."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import TextIO

# Tried in order when no encoding is given; latin-1 accepts any byte sequence.
FALLBACK_ENCODINGS = ("utf-8-sig", "latin-1")


def _parse(fh: TextIO, delimiter: str | None) -> dict[str, list[str]]:
    if delimiter is None:
        sample = fh.read(4096)
        fh.seek(0)
        try:
            delimiter = csv.Sniffer().sniff(sample, delimiters=",;\t|").delimiter
        except csv.Error:
            delimiter = ","
    reader = csv.DictReader(fh, delimiter=delimiter)
    if not reader.fieldnames:
        return {}
    columns: dict[str, list[str]] = {name: [] for name in reader.fieldnames}
    for row in reader:
        for name in reader.fieldnames:
            value = row.get(name)
            columns[name].append("" if value is None else value.strip())
    return columns


def read_columns(
    path: Path, delimiter: str | None = None, encoding: str | None = None
) -> dict[str, list[str]]:
    """Read ``path`` and return ``{header: [values...]}``.

    If ``delimiter`` is None the dialect is sniffed from the first 4 KB.
    If ``encoding`` is None, UTF-8 is tried first, then Latin-1.
    """
    encodings = (encoding,) if encoding else FALLBACK_ENCODINGS
    for i, enc in enumerate(encodings):
        try:
            with path.open(newline="", encoding=enc) as fh:
                return _parse(fh, delimiter)
        except UnicodeDecodeError:
            if i == len(encodings) - 1:
                raise
    return {}  # unreachable
