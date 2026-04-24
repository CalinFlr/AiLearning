# Exercitiul 1 — Fan-out / Fan-in

Pattern: un task mare spart in bucati independente, rulate in paralel.

```
Orchestrator (Claude principal)
├── Agent 1: calitate cod      → in paralel
├── Agent 2: acoperire teste   → in paralel
├── Agent 3: securitate        → in paralel
└── Agent 4: structura         → in paralel
          ↓ toate rezultatele
Orchestrator sintetizeaza (Fan-in)
```

**Cand se foloseste:** task-ul se poate sparge in bucati independente.

---

## Orchestrator

**Prompt primit:** "Fa un audit complet al proiectului nivel1/exercitii/src/ cu 4 agenti in paralel"

**Decizii luate:**
1. Identifica 4 dimensiuni independente de analizat
2. Lanseaza toti 4 agenti simultan (`run_in_background=True`)
3. Asteapta notificarile de finalizare
4. Citeste output-urile si sintetizeaza raportul final (Fan-in)

---

## Agent 1 — Calitate cod

```python
Agent(
    description="Audit: calitatea codului",
    run_in_background=True,
    prompt="""Analizeaza calitatea codului din C:/Workspace/AI_Learning/nivel1/exercitii/src/.
Citeste toate fisierele .py. Evalueaza: naming conventions, complexitate, duplicare cod, structura.
Da un scor 1-10 si top 3 probleme concrete cu linia de cod."""
)
```

**Rezultat:** scor 6/10 — ID fragil, duplicare logica, naming inconsistent

---

## Agent 2 — Acoperire teste

```python
Agent(
    description="Audit: acoperire teste",
    run_in_background=True,
    prompt="""Analizeaza testele din C:/Workspace/AI_Learning/nivel1/exercitii/src/.
Citeste calculator.py si test_calculator.py. Identifica: ce functii sunt testate,
ce edge cases lipsesc, ce functii nu au teste deloc.
Da un scor de acoperire estimat (%) si top 3 teste care lipsesc."""
)
```

**Rezultat:** 52-55% — putere/modulo/radical netestati, calculeaza incomplet

---

## Agent 3 — Securitate si robustete

```python
Agent(
    description="Audit: securitate si robustete",
    run_in_background=True,
    prompt="""Analizeaza robustetea codului din C:/Workspace/AI_Learning/nivel1/exercitii/src/.
Citeste toate fisierele .py. Cauta: input validation lipsa, exception handling slab,
operatii nesigure, date hardcodate.
Da un scor 1-10 si top 3 vulnerabilitati concrete."""
)
```

**Rezultat:** scor 4/10 — 0 validare input, race condition ID, paths hardcodate

---

## Agent 4 — Structura si arhitectura

```python
Agent(
    description="Audit: structura si arhitectura",
    run_in_background=True,
    prompt="""Analizeaza structura si arhitectura proiectului din C:/Workspace/AI_Learning/nivel1/exercitii/.
Citeste toate fisierele .py si structura de directoare. Evalueaza: organizarea fisierelor,
separarea responsabilitatilor, dependente intre module, patterns folosite.
Da un scor 1-10 si top 3 recomandari arhitecturale."""
)
```

**Rezultat:** scor 4.5/10 — fara config central, sys.path hack, N+1 reads

---

## Fan-in — Sinteza orchestratorului

Dupa ce toti 4 agenti au terminat:
- Scor mediu: (6 + 5.5 + 4 + 4.5) / 4 = **5/10**
- Probleme convergente (2+ agenti = prioritate maxima):
  - ID fragil `len(todos)+1` — Securitate + Arhitectura
  - Paths hardcodate — Securitate + Arhitectura
  - Teste lipsa — Teste + Arhitectura
