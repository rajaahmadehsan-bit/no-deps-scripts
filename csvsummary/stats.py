"""Per-column statistics."""

from __future__ import annotations

import statistics
from collections import Counter
from dataclasses import dataclass, field


@dataclass
class ColumnSummary:
    name: str
    count: int
    missing: int
    kind: str  # "numeric" or "text"
    unique: int
    minimum: float | None = None
    maximum: float | None = None
    mean: float | None = None
    median: float | None = None
    stdev: float | None = None
    top: list[tuple[str, int]] = field(default_factory=list)


def _to_float(value: str) -> float | None:
    try:
        return float(value.replace(",", ""))
    except ValueError:
        return None


def summarize_column(name: str, values: list[str], top_n: int = 3) -> ColumnSummary:
    present = [v for v in values if v != ""]
    summary = ColumnSummary(
        name=name,
        count=len(values),
        missing=len(values) - len(present),
        kind="text",
        unique=len(set(present)),
    )
    numbers = [_to_float(v) for v in present]
    if present and all(n is not None for n in numbers):
        nums = [n for n in numbers if n is not None]
        summary.kind = "numeric"
        summary.minimum = min(nums)
        summary.maximum = max(nums)
        summary.mean = statistics.fmean(nums)
        summary.median = statistics.median(nums)
        summary.stdev = statistics.stdev(nums) if len(nums) > 1 else 0.0
    else:
        summary.top = Counter(present).most_common(top_n)
    return summary
