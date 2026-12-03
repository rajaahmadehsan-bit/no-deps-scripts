"""Plan and perform file moves."""

from __future__ import annotations

import shutil
from dataclasses import dataclass
from pathlib import Path

from organizer.rules import DEFAULT_RULES, category_for
from utils.fs import ensure_dir, unique_path


@dataclass(frozen=True)
class Move:
    source: Path
    destination: Path


def plan_moves(directory: Path, rules=DEFAULT_RULES, include_hidden: bool = False) -> list[Move]:
    """Return the moves needed to organize the top level of ``directory``."""
    moves: list[Move] = []
    for entry in sorted(directory.iterdir()):
        if not entry.is_file():
            continue
        if entry.name.startswith(".") and not include_hidden:
            continue
        category = category_for(entry, rules)
        moves.append(Move(entry, directory / category / entry.name))
    return moves


def apply_moves(moves: list[Move]) -> list[Move]:
    """Execute ``moves``; returns the moves actually performed (with final paths)."""
    done: list[Move] = []
    for move in moves:
        ensure_dir(move.destination.parent)
        target = unique_path(move.destination)
        shutil.move(str(move.source), str(target))
        done.append(Move(move.source, target))
    return done
