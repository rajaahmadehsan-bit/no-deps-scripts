"""`csv` sub-command."""

from __future__ import annotations

import argparse
import csv
import json
from dataclasses import asdict
from pathlib import Path

from csvsummary.reader import read_columns
from csvsummary.stats import summarize_column
from utils.fmt import render_table
from utils.log import get_logger


def register(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("csv", help="summarize a CSV file")
    p.add_argument("file", type=Path, help="CSV file to summarize")
    p.add_argument("--delimiter", help="field delimiter (auto-detected by default)")
    p.add_argument("--encoding", help="file encoding (default: UTF-8, falling back to Latin-1)")
    p.add_argument("--json", action="store_true", help="output JSON instead of a table")
    p.set_defaults(func=run)


def _fmt(value: float | None) -> str:
    return "" if value is None else f"{value:,.2f}"


def run(args: argparse.Namespace) -> int:
    log = get_logger("csvsummary", args.verbose)
    if not args.file.is_file():
        log.error("file not found: %s", args.file)
        return 2

    try:
        columns = read_columns(args.file, args.delimiter, args.encoding)
    except (OSError, UnicodeDecodeError, LookupError, csv.Error) as exc:
        log.error("could not read %s: %s", args.file, exc)
        return 2
    if not columns:
        print("No columns found.")
        return 1

    summaries = [summarize_column(name, values) for name, values in columns.items()]

    if args.json:
        print(json.dumps([asdict(s) for s in summaries], indent=2))
        return 0

    rows_count = summaries[0].count
    print(f"{args.file.name}: {rows_count} row(s), {len(summaries)} column(s)\n")
    rows = []
    for s in summaries:
        top = ", ".join(f"{v} ({c})" for v, c in s.top)
        rows.append([s.name, s.kind, s.missing, s.unique,
                     _fmt(s.minimum), _fmt(s.maximum), _fmt(s.mean), _fmt(s.median), top])
    headers = ["Column", "Type", "Missing", "Unique", "Min", "Max", "Mean", "Median", "Top values"]
    print(render_table(headers, rows))
    return 0
