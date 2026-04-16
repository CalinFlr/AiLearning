# Exercitiul 4 — Orchestrator Explicit + A2A Loop

Task: adauga `sterge_todo(todo_id)` in todo_manager.py

## Ce e diferit fata de Ex 1-3

| | Ex 1-3 | Ex 4 |
|--|--------|------|
| Orchestrator | implicit (decizii din zbor) | algoritm scris in fisier |
| Comunicare agenti | prin mine | prin fisiere partajate (A2A) |
| Flow | liniar / paralel | loop cu conditie |

## A2A prin fisiere partajate

```
shared/design.json     ← Architect scrie,  Developer citeste
shared/diff.md         ← Developer scrie,  Reviewer citeste
shared/review.json     ← Reviewer scrie,   Developer re-citeste (daca REQUEST_CHANGES)
shared/test_report.md  ← Tester scrie,     Orchestrator citeste
```

## Algoritmul orchestratorului

```
lanseaza Architect → asteapta design.json

iteratie = 0, approved = False

cat timp (not approved) si (iteratie < 3):
    lanseaza Developer  → citeste design.json + review.json (daca exista)
    asteapta diff.md

    lanseaza Reviewer   → citeste diff.md
    asteapta review.json

    daca review["decizie"] == "APPROVE":
        approved = True
    altfel:
        iteratie += 1

daca approved:
    lanseaza Tester → asteapta test_report.md
```

**Executie reala:** APPROVE la iteratia 1 (scor 9/10), loop nu s-a activat.

---

## Agent 1 — Architect (foreground)

```python
Agent(
    description="Architect: analiza si design",
    prompt="""Esti Architect Agent. Analizeaza codul existent si produce un design.

TASK: Adauga sterge_todo(todo_id) in todo_manager.py

Citeste: C:/Workspace/AI_Learning/nivel1/exercitii/src/todo_manager.py

Analizeaza marcheaza_completat() — e modelul de urmat.

Scrie C:/Workspace/AI_Learning/nivel6/exercitii/shared/design.json:
{
  "functie": "sterge_todo",
  "parametri": ["todo_id"],
  "logica": "descriere pas cu pas",
  "cod_propus": "codul Python exact",
  "pozitie_in_fisier": "dupa ce functie se insereaza",
  "edge_cases": ["lista cazuri limita"]
}"""
)
```

**Rezultat:** design.json scris cu cod propus complet

---

## Agent 2 — Developer (loop, max 3 iteratii)

```python
Agent(
    description="Developer: implementare sterge_todo",
    prompt="""Esti Developer Agent.

Pasul 1 — Citeste design-ul:
C:/Workspace/AI_Learning/nivel6/exercitii/shared/design.json

Pasul 2 — Verifica feedback anterior (poate lipsi la prima iteratie):
C:/Workspace/AI_Learning/nivel6/exercitii/shared/review.json

Pasul 3 — Implementeaza in:
C:/Workspace/AI_Learning/nivel1/exercitii/src/todo_manager.py
Adauga sterge_todo() dupa marcheaza_completat().
Daca exista review cu REQUEST_CHANGES, aplica toate problemele listate.

Pasul 4 — Scrie C:/Workspace/AI_Learning/nivel6/exercitii/shared/diff.md:
## Implementare: sterge_todo
### Cod adaugat
### Decizii
### Edge cases tratate
### Modificari fata de review anterior (daca aplicabil)"""
)
```

**Rezultat:** functia implementata, diff.md scris

---

## Agent 3 — Reviewer (loop, citeste diff.md)

```python
Agent(
    description="Reviewer: code review strict",
    prompt="""Esti Reviewer Agent.

Pasul 1 — Citeste:
- C:/Workspace/AI_Learning/nivel6/exercitii/shared/diff.md
- C:/Workspace/AI_Learning/nivel1/exercitii/src/todo_manager.py

Pasul 2 — Evalueaza: corectitudine, edge cases, consistenta cu restul codului.

Pasul 3 — Scrie C:/Workspace/AI_Learning/nivel6/exercitii/shared/review.json:
{
  "decizie": "APPROVE" sau "REQUEST_CHANGES",
  "scor": 1-10,
  "puncte_pozitive": ["..."],
  "probleme": [
    {
      "severitate": "CRITICA/MEDIE/MICA",
      "descriere": "...",
      "linie_cod": "...",
      "fix_sugerat": "..."
    }
  ],
  "iteratie": 1
}

REGULA: fara probleme CRITICE sau MEDII → APPROVE."""
)
```

**Rezultat:** APPROVE (scor 9/10) la iteratia 1 — loop nu s-a activat

---

## Agent 4 — Tester (doar daca APPROVE)

```python
Agent(
    description="Tester: verifica implementarea",
    prompt="""Esti Tester Agent.

Pasul 1 — Citeste: C:/Workspace/AI_Learning/nivel1/exercitii/src/todo_manager.py

Pasul 2 — Ruleaza testele existente:
python C:/Workspace/AI_Learning/nivel1/exercitii/src/test_calculator.py

Pasul 3 — Testeaza sterge_todo() manual prin python -c:
- returneaza todo-ul sters
- todo-ul dispare din lista
- ValueError pentru id inexistent

Pasul 4 — Curata: reseteaza todos.json la []

Pasul 5 — Scrie C:/Workspace/AI_Learning/nivel6/exercitii/shared/test_report.md:
## Test Report: sterge_todo
### Teste existente: PASS/FAIL
### Teste noi: PASS/FAIL
### Concluzie: VERIFIED sau FAILED"""
)
```

**Rezultat:** VERIFIED — toate testele trec
