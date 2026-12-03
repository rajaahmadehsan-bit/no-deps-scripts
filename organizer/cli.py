"""`organize` sub-command."""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path

from organizer.core import apply_moves, plan_moves
from utils.fmt import render_table
from utils.log import get_logger


def register(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("organize", help="sort files into folders by type")
    p.add_argument("directory", type=Path, help="directory to organize")
    p.add_argument("--apply", action="store_true", help="actually move files (default: dry run)")
    p.add_argument("--hidden", action="store_true", help="include dotfiles")
    p.set_defaults(func=run)


def run(args: argparse.Namespace) -> int:
    log = get_logger("organizer", args.verbose)
    directory: Path = args.directory
    if not directory.is_dir():
        log.error("not a directory: %s", directory)
        return 2

    moves = plan_moves(directory, include_hidden=args.hidden)
    if not moves:
        print("Nothing to organize.")
        return 0

    counts = Counter(m.destination.parent.name for m in moves)
    print(render_table(["Category", "Files"], sorted(counts.items())))

    if not args.apply:
        print(f"\nDry run: {len(moves)} file(s) would be moved. Use --apply to move them.")
        for m in moves:
            log.debug("%s -> %s", m.source.name, m.destination.relative_to(directory))
        return 0

    done = apply_moves(moves)
    print(f"\nMoved {len(done)} file(s).")
    return 0
