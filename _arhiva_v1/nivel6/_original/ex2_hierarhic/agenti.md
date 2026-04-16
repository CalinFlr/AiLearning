# Exercitiul 2 — Hierarhic

Pattern: echipe cu roluri clare, faze dependente una de alta.

```
Orchestrator (Claude principal)
├── Research team   [faza 1 — foreground, blocant]
├── Dev team        [faza 2 — 2 workeri in paralel, background]
│   ├── Worker 1: config.py
│   └── Worker 2: todo_manager.py
└── QA team         [faza 3 — foreground, dupa dev]
```

**Cand se foloseste:** fazele depind una de alta, dar in cadrul unei faze lucrurile pot fi paralele.

---

## Orchestrator

**Prompt primit:** "Exercitiul 2 — Hierarhic: Feature development complet"

**Decizii luate:**
1. Imparte feature-ul in 3 faze: Research → Dev → QA
2. Faza 1 foreground — trebuie spec inainte de cod
3. Faza 2 doi workeri in paralel — fisierele sunt independente
4. Faza 3 foreground — trebuie codul livrat inainte de teste

**Feature livrat:** config.py + todo_manager.py refactorizat + 11 teste trec

---

## Faza 1 — Research team (foreground)

```python
Agent(
    description="Research team: spec tehnic",
    # run_in_background=False  ← default, orchestratorul asteapta
    prompt="""Esti Research team lead. Citeste aceste fisiere si produce o
specificatie tehnica exacta pentru ce trebuie implementat.

Fisiere de citit:
- C:/Workspace/AI_Learning/nivel1/exercitii/src/calculator.py
- C:/Workspace/AI_Learning/nivel1/exercitii/src/todo_manager.py
- C:/Workspace/AI_Learning/nivel1/exercitii/src/test_calculator.py
- C:/Workspace/AI_Learning/nivel1/exercitii/scripts/analiza.py

Produce o specificatie tehnica cu:
1. Continutul exact al fisierului config.py care trebuie creat in src/
2. Exact ce linii trebuie modificate in todo_manager.py
3. Exact ce teste lipsesc pentru putere, modulo, radical — cod gata de copiat

Fii precis, da cod gata de copiat. Nu implementa nimic, doar specifica."""
)
```

**Rezultat:** spec tehnica detaliata cu cod exact pentru toate 3 modificari

---

## Faza 2 — Dev team (2 workeri in paralel, background)

Lansati simultan dupa ce Research a terminat. Fisierele sunt independente → fara conflict.

### Dev Worker 1 — config.py

```python
Agent(
    description="Dev Worker 1: creaza config.py",
    run_in_background=True,
    prompt="""Esti Dev Worker 1. Creaza fisierul:
C:/Workspace/AI_Learning/nivel1/exercitii/src/config.py

Continut:
    from pathlib import Path
    BASE_DIR = Path(__file__).resolve().parent.parent
    DATA_DIR = BASE_DIR / "data"
    TODOS_FILE = DATA_DIR / "todos.json"
    SAMPLE_DATA_FILE = DATA_DIR / "sample_data.json"

Dupa creare, verifica citind fisierul inapoi. Raporteaza SUCCESS sau FAILED."""
)
```

**Rezultat:** SUCCESS — config.py creat si verificat

### Dev Worker 2 — todo_manager.py

```python
Agent(
    description="Dev Worker 2: actualizeaza todo_manager.py",
    run_in_background=True,
    prompt="""Esti Dev Worker 2. Modifica todo_manager.py:
C:/Workspace/AI_Learning/nivel1/exercitii/src/todo_manager.py

Modificari:
1. Inlocuieste TODO_FILE = "data/todos.json" cu:
       from config import TODOS_FILE
       TODO_FILE = TODOS_FILE

2. In salveaza_todos(), inlocuieste:
       os.makedirs(os.path.dirname(TODO_FILE), exist_ok=True)
   cu:
       os.makedirs(TODO_FILE.parent, exist_ok=True)

Citeste fisierul inainte si dupa. Raporteaza SUCCESS sau FAILED."""
)
```

**Rezultat:** SUCCESS — ambele modificari aplicate corect

---

## Faza 3 — QA team (foreground, dupa dev)

Orchestratorul asteapta notificarile de la ambii Dev workeri, confirma SUCCESS, apoi lanseaza QA.

```python
Agent(
    description="QA team: teste noi + verificare",
    # run_in_background=False  ← default
    prompt="""Esti QA team lead. Dev team a terminat implementarea.

Pasul 1 — Citeste starea curenta:
- C:/Workspace/AI_Learning/nivel1/exercitii/src/test_calculator.py
- C:/Workspace/AI_Learning/nivel1/exercitii/src/calculator.py

Pasul 2 — Adauga in test_calculator.py:
1. Actualizeaza import-ul pentru putere, modulo, radical
2. Adauga 5 functii: test_putere, test_modulo, test_modulo_la_zero,
   test_radical, test_radical_negativ
3. Actualizeaza lista teste din ruleaza_toate()

Pasul 3 — Ruleaza testele:
python C:/Workspace/AI_Learning/nivel1/exercitii/src/test_calculator.py

Pasul 4 — Raporteaza: cate teste au trecut, cate au picat, orice erori."""
)
```

**Rezultat:** 11/11 teste trec
