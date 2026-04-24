# Ex 4 — TaskCreate: Tracking explicit al progresului

## Ce sunt Tasks

Tasks = o lista vizibila de sub-sarcini pe care Claude le poate crea si bifa.
Ajuta la:
- Urmari progresul unui task complex
- Vedea ce ramane de facut
- Coordona lucrul intre pasi

## Tool-urile de Tasks

```python
# Creeaza un task nou
TaskCreate(title="Analizeaza calculator.py", description="Gaseste probleme de cod")
# Returneaza: task_id

# Actualizeaza status
TaskUpdate(task_id="t1", status="in_progress")
TaskUpdate(task_id="t1", status="completed")

# Listeaza toate task-urile
TaskList()

# Citeste detalii task
TaskGet(task_id="t1")
```

Status-uri posibile: `pending`, `in_progress`, `completed`, `failed`

## Exercitiu A — Workflow cu tasks

> Spune lui Claude:
```
Vreau sa imbunatatesti nivel1/exercitii/src/ .
Creeaza task-uri pentru fiecare pas si marcheaza-le pe masura ce le faci:
1. Analizeaza toate fisierele Python
2. Identifica problemele (validare, type hints, teste lipsa)
3. Fix calculator.py
4. Fix todo_manager.py
5. Ruleaza testele si verifica ca trec
```

**Ce inveti:** Cum sa ceri explicit task tracking pentru lucru complex.

## Exercitiu B — Tasks + Sub-agenti

> Spune lui Claude:
```
Creeaza task-uri pentru un audit al proiectului:
- Task 1: Audit calculator.py (lansat ca sub-agent)
- Task 2: Audit todo_manager.py (lansat ca sub-agent)
- Task 3: Sintetizeaza rezultatele

Lanseaza Task 1 si Task 2 in paralel, asteapta, apoi executa Task 3.
Actualizeaza status-ul fiecarui task.
```

## Cum arata tasks in UI

Cand Claude creeaza tasks, acestea apar vizibil in conversatie ca o lista:

```
[ ] Analizeaza calculator.py
[ ] Analizeaza todo_manager.py
[ ] Sintetizeaza rezultatele
```

Pe masura ce sunt completate:
```
[x] Analizeaza calculator.py
[x] Analizeaza todo_manager.py
[ ] Sintetizeaza rezultatele  ← in progress
```

## TaskOutput — Output structurat

```python
TaskOutput(
    task_id="t1",
    output="calculator.py: 3 probleme gasite — lipsesc type hints la 2 functii, fara validare in divide()"
)
```

Util cand un sub-agent trebuie sa raporteze rezultatul unui task specific.

## Pattern recomandat pentru taskuri complexe

```
1. TaskCreate() pentru fiecare sub-sarcina
2. TaskUpdate(status="in_progress") cand incepi
3. [executa sub-sarcina]
4. TaskUpdate(status="completed") cand termini
5. Repeta pentru urmatorul task
```

## Cand sa ceri task tracking

- Taskuri cu 4+ pasi
- Cand vrei sa poti monitoriza progresul
- Cand exista dependinte intre pasi
- Cand implica mai multi sub-agenti

**Sfat:** Daca nu ceri explicit task-uri, Claude poate sa nu le creeze.
Cere explicit: "Creeaza task-uri pentru fiecare pas" sau "Foloseste TaskCreate".
