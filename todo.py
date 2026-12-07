"""A simple command-line to-do list.

Tasks are stored in a file called tasks.txt next to this script,
so they are still there when you run the program again.

Usage:
    python todo.py add "Buy groceries"
    python todo.py list
    python todo.py done 2
    python todo.py remove 1
"""

import sys
from pathlib import Path

TASKS_FILE = Path(__file__).with_name("tasks.txt")


def load_tasks():
    """Read tasks from the file. Returns a list of (done, text) tuples."""
    if not TASKS_FILE.exists():
        return []
    tasks = []
    for line in TASKS_FILE.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        done = line.startswith("[x]")
        text = line[4:] if line[:3] in ("[x]", "[ ]") else line
        tasks.append((done, text.strip()))
    return tasks


def save_tasks(tasks):
    """Write all tasks back to the file."""
    lines = []
    for done, text in tasks:
        mark = "[x]" if done else "[ ]"
        lines.append(f"{mark} {text}")
    TASKS_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")


def add_task(text):
    tasks = load_tasks()
    tasks.append((False, text))
    save_tasks(tasks)
    print(f"Added: {text}")


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet. Add one with: python todo.py add \"your task\"")
        return
    for i, (done, text) in enumerate(tasks, start=1):
        mark = "[x]" if done else "[ ]"
        print(f"{i}. {mark} {text}")


def mark_done(number):
    tasks = load_tasks()
    if not 1 <= number <= len(tasks):
        print(f"No task number {number}.")
        return
    done, text = tasks[number - 1]
    tasks[number - 1] = (True, text)
    save_tasks(tasks)
    print(f"Done: {text}")


def remove_task(number):
    tasks = load_tasks()
    if not 1 <= number <= len(tasks):
        print(f"No task number {number}.")
        return
    _, text = tasks.pop(number - 1)
    save_tasks(tasks)
    print(f"Removed: {text}")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    command = sys.argv[1].lower()

    if command == "add" and len(sys.argv) >= 3:
        add_task(" ".join(sys.argv[2:]))
    elif command == "list":
        list_tasks()
    elif command == "done" and len(sys.argv) == 3 and sys.argv[2].isdigit():
        mark_done(int(sys.argv[2]))
    elif command == "remove" and len(sys.argv) == 3 and sys.argv[2].isdigit():
        remove_task(int(sys.argv[2]))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
