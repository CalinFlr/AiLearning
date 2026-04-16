# Exercitiul 3 — Specialist Panel

Pattern: aceeasi problema analizata din perspective multiple simultan.

```
Orchestrator pune o intrebare (code review)
├── Expert Securitate       → opinie
├── Expert Performanta      → opinie
├── Expert Mentenabilitate  → opinie
└── Expert Testabilitate    → opinie
          ↓
Orchestrator sintetizeaza + identifica convergenta
```

**Cand se foloseste:** vrei multiple perspective asupra aceleiasi probleme.
Diferenta fata de Fan-out: acelasi cod, unghiuri diferite (nu task-uri diferite).

---

## Orchestrator

**Prompt primit:** "ex 3"

**Decizii luate:**
1. Codul de analizat: tot ce s-a livrat in Ex 2 (config.py, todo_manager.py, calculator.py, test_calculator.py)
2. 4 perspective independente → 4 agenti in paralel
3. Fiecare primeste aceleasi fisiere dar instructiuni diferite
4. Sintetizeaza: scoruri, convergenta, insight-uri unice per expert

---

## Expert 1 — Securitate

```python
Agent(
    description="Expert Securitate: code review",
    run_in_background=True,
    prompt="""Esti un expert in SECURITATE si robustete.
Fa un code review strict din perspectiva securitatii.

Citeste:
- C:/Workspace/AI_Learning/nivel1/exercitii/src/config.py
- C:/Workspace/AI_Learning/nivel1/exercitii/src/todo_manager.py
- C:/Workspace/AI_Learning/nivel1/exercitii/src/calculator.py

Evalueaza DOAR: input validation, exception handling, path traversal,
data integrity, race conditions, comportament la date corupte.

Da: scor 1-10, top 3 riscuri cu linia de cod, recomandare principala.
Maxim 300 cuvinte."""
)
```

**Rezultat:** 4/10 — race condition + data corruption, zero input validation, JSON fara schema validation

---

## Expert 2 — Performanta

```python
Agent(
    description="Expert Performanta: code review",
    run_in_background=True,
    prompt="""Esti un expert in PERFORMANTA si eficienta.
Fa un code review strict din perspectiva performantei.

Citeste:
- C:/Workspace/AI_Learning/nivel1/exercitii/src/config.py
- C:/Workspace/AI_Learning/nivel1/exercitii/src/todo_manager.py
- C:/Workspace/AI_Learning/nivel1/exercitii/src/calculator.py

Evalueaza DOAR: I/O inutil, complexitate algoritmica,
memory usage, operatii costisitoare in bucle, caching lipsit.

Da: scor 1-10, top 3 probleme cu linia de cod, recomandare principala.
Maxim 300 cuvinte."""
)
```

**Rezultat:** 4/10 — I/O redundant la fiecare operatie, dict rebuild in calculeaza(), cautare O(n) fara index

---

## Expert 3 — Mentenabilitate

```python
Agent(
    description="Expert Mentenabilitate: code review",
    run_in_background=True,
    prompt="""Esti un expert in MENTENABILITATE si design de cod.
Fa un code review strict din perspectiva mentenabilitatii.

Citeste:
- C:/Workspace/AI_Learning/nivel1/exercitii/src/config.py
- C:/Workspace/AI_Learning/nivel1/exercitii/src/todo_manager.py
- C:/Workspace/AI_Learning/nivel1/exercitii/src/calculator.py

Evalueaza DOAR: claritatea codului, Single Responsibility,
coupling/cohesion, extensibilitate, documentatie si naming.

Da: scor 1-10, top 3 probleme cu linia de cod, recomandare principala.
Maxim 300 cuvinte."""
)
```

**Rezultat:** 5.5/10 — alias TODO_FILE=TODOS_FILE inutil, ID fragil, radical lipseste din dispatcher

---

## Expert 4 — Testabilitate

```python
Agent(
    description="Expert Testabilitate: code review",
    run_in_background=True,
    prompt="""Esti un expert in TESTABILITATE si quality assurance.
Fa un code review strict din perspectiva testabilitatii.

Citeste:
- C:/Workspace/AI_Learning/nivel1/exercitii/src/config.py
- C:/Workspace/AI_Learning/nivel1/exercitii/src/todo_manager.py
- C:/Workspace/AI_Learning/nivel1/exercitii/src/calculator.py
- C:/Workspace/AI_Learning/nivel1/exercitii/src/test_calculator.py

Evalueaza DOAR: cat de usor e sa scrii teste unitare,
dependinte hard-coded care blocheaza mock-ul,
functii pure vs efecte secundare, acoperire reala vs posibila.

Da: scor 1-10, top 3 probleme cu linia de cod, recomandare principala.
Maxim 300 cuvinte."""
)
```

**Rezultat:** 5/10 — TODO_FILE global imposibil de suprascris, I/O implicit in toate functiile, todo_manager.py are 0% acoperire

---

## Sinteza orchestratorului

| Expert | Scor | Insight unic |
|--------|------|-------------|
| Securitate | 4/10 | race condition + atomic writes |
| Performanta | 4/10 | dict rebuild la fiecare apel calculeaza() |
| Mentenabilitate | 5.5/10 | radical lipseste din dispatcher |
| Testabilitate | 5/10 | 0% coverage pe todo_manager.py |

**Scor mediu: 4.6/10**

**Convergenta (2+ experti):**
- ID fragil `len(todos)+1` — Securitate + Mentenabilitate
- TODO_FILE alias inutil — Mentenabilitate + Testabilitate
- Zero input validation — Securitate + Mentenabilitate
