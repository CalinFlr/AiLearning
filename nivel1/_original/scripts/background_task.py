"""
Script pentru ex7_monitor.md — ruleaza in background si scrie log.

Simuleaza procesarea unui fisier de todos:
- Citeste todos.json
- "Proceseaza" fiecare item (sleep)
- Scrie progresul in progress.log
"""

import json
import time
import sys
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
TODOS_FILE = DATA_DIR / "todos.json"
LOG_FILE = DATA_DIR / "progress.log"


def main():
    print("START procesare todos", flush=True)

    if not TODOS_FILE.exists():
        print("ERROR: todos.json nu exista", flush=True)
        sys.exit(1)

    with open(TODOS_FILE) as f:
        todos = json.load(f)

    total = len(todos)
    LOG_FILE.write_text("")  # reset log

    for i, todo in enumerate(todos, 1):
        msg = f"[{i}/{total}] Procesez: {todo.get('titlu', todo.get('task', '?'))}"
        print(msg, flush=True)
        LOG_FILE.open("a").write(msg + "\n")
        time.sleep(2)  # simuleaza munca

    done_msg = f"DONE: {total} todos procesate"
    print(done_msg, flush=True)
    LOG_FILE.open("a").write(done_msg + "\n")


if __name__ == "__main__":
    main()
