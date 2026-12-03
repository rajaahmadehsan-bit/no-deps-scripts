"""Persistence for todo tasks."""

from __future__ import annotations

import json
import os
from pathlib import Path

from todo.models import PRIORITIES, Task

DEFAULT_PATH = Path.home() / ".todo.json"


class StoreError(Exception):
    """Raised when the storage file cannot be read."""


def default_path() -> Path:
    """Storage file, overridable with the TODO_FILE environment variable."""
    return Path(os.environ.get("TODO_FILE", DEFAULT_PATH))


class TodoStore:
    def __init__(self, path: Path | None = None) -> None:
        self.path = path or default_path()
        self.tasks: list[Task] = self._load()

    def _load(self) -> list[Task]:
        if not self.path.exists():
            return []
        try:
            with self.path.open(encoding="utf-8") as fh:
                return [Task.from_dict(d) for d in json.load(fh)]
        except (OSError, ValueError, TypeError) as exc:
            raise StoreError(f"cannot read todo file {self.path}: {exc}") from exc

    def save(self) -> None:
        tmp = self.path.with_suffix(self.path.suffix + ".tmp")
        with tmp.open("w", encoding="utf-8") as fh:
            json.dump([t.to_dict() for t in self.tasks], fh, indent=2)
        tmp.replace(self.path)

    def add(self, title: str, priority: str = "normal") -> Task:
        if priority not in PRIORITIES:
            raise ValueError(f"priority must be one of {PRIORITIES}")
        next_id = max((t.id for t in self.tasks), default=0) + 1
        task = Task(id=next_id, title=title, priority=priority)
        self.tasks.append(task)
        self.save()
        return task

    def get(self, task_id: int) -> Task:
        for task in self.tasks:
            if task.id == task_id:
                return task
        raise KeyError(task_id)

    def complete(self, task_id: int) -> Task:
        task = self.get(task_id)
        task.mark_done()
        self.save()
        return task

    def remove(self, task_id: int) -> Task:
        task = self.get(task_id)
        self.tasks.remove(task)
        self.save()
        return task

    def clear_done(self) -> int:
        before = len(self.tasks)
        self.tasks = [t for t in self.tasks if not t.done]
        self.save()
        return before - len(self.tasks)

    def listing(self, include_done: bool = False) -> list[Task]:
        order = {p: i for i, p in enumerate(reversed(PRIORITIES))}
        tasks = self.tasks if include_done else [t for t in self.tasks if not t.done]
        return sorted(tasks, key=lambda t: (t.done, order[t.priority], t.id))
