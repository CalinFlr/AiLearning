# Nivelul 7 — Multi-agent Workflows

Sisteme complexe unde mai multi agenti colaboreaza cu roluri clare.

**Nota:** Exercitiile practice sunt in `nivel6/exercitii/` (din sesiunea anterioara).
Aceasta sectiune documenteaza pattern-urile si conceptele.

---

## Pattern-uri multi-agent

### Pattern 1: Fan-out / Fan-in

```
Orchestrator
├── Agent A (task 1) ─┐
├── Agent B (task 2) ─┼── sintetizeaza ── Rezultat final
└── Agent C (task 3) ─┘
```

- **Fan-out:** distribuie taskuri in paralel
- **Fan-in:** colecteaza si sintetizeaza rezultatele
- **Cand:** taskuri independente care se combina la final

> Exercitiu: `nivel6/exercitii/ex1_fan_out/`

---

### Pattern 2: Ierarhic (Echipe cu faze)

```
Manager
├── Faza 1: Architect → design.md
├── Faza 2: Developer → implementare
└── Faza 3: Tester → validare
```

- **Cand:** taskuri cu dependinte clare (faza 2 depinde de faza 1)
- **Avantaj:** specializare pe rol

> Exercitiu: `nivel6/exercitii/ex2_hierarhic/`

---

### Pattern 3: Specialist Panel

```
Coordonator
├── Expert A (perspectiva 1) ─┐
├── Expert B (perspectiva 2) ─┼── decizie finala
└── Expert C (perspectiva 3) ─┘
```

- **Cand:** o decizie beneficiaza de mai multe perspective
- **Exemplu:** code review din 3 unghiuri diferite

> Exercitiu: `nivel6/exercitii/ex3_specialist_panel/`

---

### Pattern 4: A2A cu Loop (Developer ↔ Reviewer)

```
Architect → design.json
         ↓
Developer ← design.json
Developer → diff.md
         ↓
Reviewer ← diff.md
Reviewer → review.json (APPROVE / CHANGES_NEEDED)
         ↓
    daca CHANGES_NEEDED → Developer (iteratie, max 3)
    daca APPROVE → Tester
```

- **A2A:** agent-to-agent prin fisiere partajate
- **Loop:** iteratii pana la APPROVE sau max 3
- **Fisiere shared:** `nivel6/exercitii/shared/`

> Exercitiu: `nivel6/exercitii/ex4_a2a_loop/`

---

## Comunicarea A2A (Agent-to-Agent)

Agentii NU se pot apela direct.
Comunica prin **fisiere partajate**:

```
nivel6/exercitii/shared/
├── design.json      ← Architect → Developer
├── diff.md          ← Developer → Reviewer
├── review.json      ← Reviewer → Developer / Tester
└── test_report.md   ← Tester → Orchestrator
```

**Regula:** fiecare agent citeste input-ul si scrie output-ul sau.

---

## Orchestratorul explicit

```
lanseaza Architect → asteapta design.json
iteratie=0, approved=False
cat timp (not approved) si (iteratie < 3):
    lanseaza Developer → citeste design.json + review.json
    asteapta diff.md
    lanseaza Reviewer → citeste diff.md
    asteapta review.json
    daca APPROVE → approved=True
    altfel → iteratie += 1
daca approved → lanseaza Tester
```

Orchestratorul este **Claude principal** — nu un agent separat.
Logica de orchestrare e scrisa explicit (nu improvizata).

> Algoritm complet: `nivel6/exercitii/ex4_a2a_loop/agenti.md`

---

## Exercitii practice

Toate exercitiile multi-agent sunt in `nivel6/exercitii/`:

| Exercitiu | Pattern | Locatie |
|-----------|---------|---------|
| Ex 1 — Fan-out | Paralel + sinteza | `nivel6/exercitii/ex1_fan_out/` |
| Ex 2 — Ierarhic | Faze secventiale | `nivel6/exercitii/ex2_hierarhic/` |
| Ex 3 — Specialist Panel | Perspective multiple | `nivel6/exercitii/ex3_specialist_panel/` |
| Ex 4 — A2A Loop | Developer ↔ Reviewer | `nivel6/exercitii/ex4_a2a_loop/` |

---

## Reset
```bash
python reset.py 7
```
