"""Todo data model."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime

PRIORITIES = ("low", "normal", "high")


def _now() -> str:
    return datetime.now().isoformat(timespec="seconds")


@dataclass
class Task:
    id: int
    title: str
    priority: str = "normal"
    done: bool = False
    created: str = field(default_factory=_now)
    completed: str | None = None

    def mark_done(self) -> None:
        self.done = True
        self.completed = _now()

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        return cls(**data)
