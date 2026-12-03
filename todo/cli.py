"""`todo` sub-command."""

from __future__ import annotations

import argparse
from pathlib import Path

from todo.models import PRIORITIES
from todo.store import StoreError, TodoStore
from utils.fmt import render_table


def register(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("todo", help="manage a todo list")
    p.add_argument("--file", type=Path, help="storage file (default: $TODO_FILE or ~/.todo.json)")
    sub = p.add_subparsers(dest="action", required=True)

    add = sub.add_parser("add", help="add a task")
    add.add_argument("title", nargs="+")
    add.add_argument("-p", "--priority", choices=PRIORITIES, default="normal")

    ls = sub.add_parser("list", help="list tasks")
    ls.add_argument("-a", "--all", action="store_true", help="include completed tasks")

    done = sub.add_parser("done", help="mark a task as done")
    done.add_argument("id", type=int)

    rm = sub.add_parser("remove", help="delete a task")
    rm.add_argument("id", type=int)

    sub.add_parser("clear", help="delete all completed tasks")
    p.set_defaults(func=run)


def run(args: argparse.Namespace) -> int:
    try:
        store = TodoStore(args.file)
    except StoreError as exc:
        print(f"Error: {exc}")
        return 2
    try:
        if args.action == "add":
            task = store.add(" ".join(args.title), args.priority)
            print(f"Added #{task.id}: {task.title}")
        elif args.action == "list":
            tasks = store.listing(include_done=args.all)
            if not tasks:
                print("No tasks.")
            else:
                rows = [[t.id, "x" if t.done else " ", t.priority, t.title] for t in tasks]
                print(render_table(["ID", "Done", "Priority", "Title"], rows))
        elif args.action == "done":
            task = store.complete(args.id)
            print(f"Completed #{task.id}: {task.title}")
        elif args.action == "remove":
            task = store.remove(args.id)
            print(f"Removed #{task.id}: {task.title}")
        elif args.action == "clear":
            print(f"Cleared {store.clear_done()} completed task(s).")
    except KeyError:
        print(f"No task with id {args.id}.")
        return 1
    return 0
