"""A local task ledger with portable briefs and human-reviewed completion."""

import argparse
import os
from pathlib import Path
import sqlite3
import sys


def nonempty(text):
    if not text.strip():
        raise argparse.ArgumentTypeError("Enter a nonempty value.")
    return text.strip()


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="record a task and its acceptance check")
    add.add_argument("task", type=nonempty)
    add.add_argument("--check", required=True, type=nonempty)
    commands.add_parser("list", help="show task IDs, states and titles")
    for command, help_text in (
        ("brief", "print this task's handoff for a fresh session"),
        ("draft", "save or revise a draft from standard input"),
        ("finish", "record a verification result from standard input and close the task"),
        ("reopen", "return a completed task to review"),
    ):
        sub = commands.add_parser(command, help=help_text)
        sub.add_argument("id", type=int)
    return parser.parse_args()


def input_record(label):
    if sys.stdin.isatty():
        print(f"Paste the {label}, then end input with Ctrl-D.", file=sys.stderr)
    text = sys.stdin.read().strip()
    if not text:
        raise SystemExit(f"An empty {label} cannot be saved.")
    return text


def run(db, args):
    db.execute("""CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY, title TEXT NOT NULL, acceptance TEXT NOT NULL,
        draft TEXT NOT NULL DEFAULT '', evidence TEXT NOT NULL DEFAULT '',
        state TEXT NOT NULL DEFAULT 'open'
    )""")
    if args.command == "add":
        row = db.execute("INSERT INTO tasks(title, acceptance) VALUES (?, ?)",
                         (args.task, args.check))
        print(f"Created task {row.lastrowid}")
        return
    if args.command == "list":
        for row in db.execute("SELECT id, state, title FROM tasks ORDER BY id"):
            print(f"{row['id']}  {row['state']:<7}  {row['title']}")
        return
    task = db.execute("SELECT * FROM tasks WHERE id = ?", (args.id,)).fetchone()
    if task is None:
        raise SystemExit(f"Task {args.id} does not exist.")
    if args.command == "brief":
        print(f"Task {args.id} ({task['state']})\n{task['title']}")
        print(f"\nAcceptance check\n{task['acceptance']}")
        if task["draft"]:
            print(f"\nSaved draft\n{task['draft']}")
        if task["evidence"]:
            print(f"\nRecorded verification\n{task['evidence']}")
        return
    if args.command == "draft":
        value = input_record("draft")
        changed = db.execute("UPDATE tasks SET draft=?, state='review' WHERE id=? AND state IN ('open','review')",
                             (value, args.id))
    elif args.command == "finish":
        value = input_record("verification result")
        changed = db.execute("UPDATE tasks SET evidence=?, state='done' WHERE id=? AND state='review'",
                             (value, args.id))
    else:
        changed = db.execute("UPDATE tasks SET state='review', evidence='' WHERE id=? AND state='done'", (args.id,))
    if not changed.rowcount:
        raise SystemExit("Check the task state with list. Save a draft before finishing, or reopen a completed task to edit it.")
    print(f"Updated task {args.id}")


def main():
    args = arguments()
    os.umask(0o077)
    root = Path.home() / ".local" / "share" / "rsi-starter"
    root.mkdir(parents=True, exist_ok=True, mode=0o700)
    db = sqlite3.connect(root / "tasks.sqlite3", timeout=10)
    db.row_factory = sqlite3.Row
    try:
        with db:
            run(db, args)
    finally:
        db.close()


if __name__ == "__main__":
    main()
