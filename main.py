"""Entry point: python main.py <command> [options]."""

from __future__ import annotations

import argparse
import sys

from csvsummary import cli as csv_cli
from organizer import cli as organizer_cli
from todo import cli as todo_cli

__version__ = "0.1.0"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="Small standard-library utilities: file organizer, CSV summary, todo list.",
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="verbose output")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)
    organizer_cli.register(sub)
    csv_cli.register(sub)
    todo_cli.register(sub)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
