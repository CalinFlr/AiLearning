"""
Manager de TODO-uri — folosit pentru practica Claude Code Basics.
"""
import json
import os
from config import TODOS_FILE

TODO_FILE = TODOS_FILE


def incarca_todos():
    if not os.path.exists(TODO_FILE):
        return []
    with open(TODO_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def salveaza_todos(todos):
    os.makedirs(TODO_FILE.parent, exist_ok=True)
    with open(TODO_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)


def adauga_todo(titlu, prioritate="medie"):
    todos = incarca_todos()
    todo = {
        "id": len(todos) + 1,
        "titlu": titlu,
        "prioritate": prioritate,
        "completat": False,
    }
    todos.append(todo)
    salveaza_todos(todos)
    return todo


def marcheaza_completat(todo_id):
    todos = incarca_todos()
    for todo in todos:
        if todo["id"] == todo_id:
            todo["completat"] = True
            salveaza_todos(todos)
            return todo
    raise ValueError(f"TODO cu id {todo_id} nu exista!")


def sterge_todo(todo_id):
    todos = incarca_todos()
    for todo in todos:
        if todo["id"] == todo_id:
            todos.remove(todo)
            salveaza_todos(todos)
            return todo
    raise ValueError(f"TODO cu id {todo_id} nu exista!")


def listeaza_todos(doar_active=False):
    todos = incarca_todos()
    if doar_active:
        return [t for t in todos if not t["completat"]]
    return todos


if __name__ == "__main__":
    adauga_todo("Invata Claude Code Basics", "inalta")
    adauga_todo("Creeaza primul skill", "medie")
    adauga_todo("Construieste un multi-agent workflow", "inalta")

    print("Toate TODO-urile:")
    for todo in listeaza_todos():
        status = "✓" if todo["completat"] else "○"
        print(f"  [{status}] {todo['id']}. {todo['titlu']} ({todo['prioritate']})")
