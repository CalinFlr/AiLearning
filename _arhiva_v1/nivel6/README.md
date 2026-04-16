# Nivelul 6 — Multi-agent Workflows

Sisteme complexe unde mai multi agenti colaboreaza cu roluri clare.

---

## Diferenta fata de Nivelul 5

| Nivel 5 | Nivel 6 |
|---------|---------|
| 1-3 agenti simpli | Sisteme cu 4+ agenti |
| Lant liniar | Retele de agenti |
| Un singur scop | Scopuri multiple coordonate |
| Orchestrator basic | Orchestrator + sub-orchestratori |

---

## Pattern 1 — Fan-out / Fan-in
```
Orchestrator
├── Worker A → task 1
├── Worker B → task 2     (toti in paralel)
├── Worker C → task 3
└── Worker D → task 4
      ↓ toate rezultatele
Orchestrator sintetizeaza
```
Folosit cand: ai un task mare care se poate sparge in bucati independente.

## Pattern 2 — Pipeline
```
Agent 1 → Agent 2 → Agent 3 → Agent 4
(fiecare primeste output-ul celui anterior)
```
Folosit cand: fiecare pas depinde strict de cel anterior.

## Pattern 3 — Hierarhic
```
Orchestrator principal
├── Sub-orchestrator A
│   ├── Worker A1
│   └── Worker A2
└── Sub-orchestrator B
    ├── Worker B1
    └── Worker B2
```
Folosit cand: problema e prea complexa pentru un singur orchestrator.

## Pattern 4 — Specialist Panel
```
Orchestrator pune o intrebare
├── Expert 1 (securitate)    → opinie
├── Expert 2 (performanta)   → opinie
├── Expert 3 (mentenabilitate) → opinie
└── Expert 4 (testabilitate) → opinie
      ↓
Orchestrator sintetizeaza toate opiniile
```
Folosit cand: vrei multiple perspective asupra aceleiasi probleme.

---

## Exercitii

### Ex 1 — Fan-out: Audit complet proiect (4 agenti in paralel)
> Analiza simultana: securitate, performanta, structura, teste

### Ex 2 — Hierarhic: Feature development complet
> Orchestrator → (Research team + Dev team + QA team)

### Ex 3 — Specialist Panel: Code review din 4 perspective

---

## Reset
```bash
python reset.py 6
```
