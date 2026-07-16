#!/usr/bin/env python3
"""
todo.py — a small CLI todo app backed by SQLite.

Usage:
    python src/todo.py add "Buy milk"
    python src/todo.py list
    python src/todo.py done 1
    python src/todo.py rm 1
"""
import argparse
import sqlite3
import sys
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "todo.db"


def get_conn(db_path: Path = DB_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            done INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    conn.commit()
    return conn


def add_task(conn: sqlite3.Connection, task: str) -> int:
    cur = conn.execute("INSERT INTO todos (task) VALUES (?)", (task,))
    conn.commit()
    return cur.lastrowid


def list_tasks(conn: sqlite3.Connection):
    return conn.execute("SELECT id, task, done FROM todos ORDER BY id").fetchall()


def complete_task(conn: sqlite3.Connection, task_id: int) -> bool:
    cur = conn.execute("UPDATE todos SET done = 1 WHERE id = ?", (task_id,))
    conn.commit()
    return cur.rowcount > 0


def remove_task(conn: sqlite3.Connection, task_id: int) -> bool:
    cur = conn.execute("DELETE FROM todos WHERE id = ?", (task_id,))
    conn.commit()
    return cur.rowcount > 0


def print_tasks(rows):
    if not rows:
        print("No tasks yet.")
        return
    for tid, task, done in rows:
        mark = "x" if done else " "
        print(f"[{mark}] {tid}: {task}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="todo", description="A tiny CLI todo app.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Add a new task")
    p_add.add_argument("task", type=str, help="Task description")

    sub.add_parser("list", help="List all tasks")

    p_done = sub.add_parser("done", help="Mark a task as done")
    p_done.add_argument("id", type=int, help="Task ID")

    p_rm = sub.add_parser("rm", help="Remove a task")
    p_rm.add_argument("id", type=int, help="Task ID")

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    conn = get_conn()

    if args.command == "add":
        tid = add_task(conn, args.task)
        print(f"Added task {tid}: {args.task}")
    elif args.command == "list":
        print_tasks(list_tasks(conn))
    elif args.command == "done":
        ok = complete_task(conn, args.id)
        print(f"Task {args.id} marked done." if ok else f"No task with id {args.id}.")
    elif args.command == "rm":
        ok = remove_task(conn, args.id)
        print(f"Task {args.id} removed." if ok else f"No task with id {args.id}.")

    conn.close()


if __name__ == "__main__":
    sys.exit(main())
