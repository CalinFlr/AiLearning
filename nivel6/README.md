# Nivelul 6 — Sub-agenti + Worktrees + Tasks

Invata sa delegi munca la sub-agenti, sa ii izolezi cu worktrees,
si sa urmaresti progresul cu task tracking.

## Structura
```
nivel6/
├── exercitii/
│   ├── src/
│   │   ├── ex1_subagenti.md        ← bazele sub-agentilor
│   │   ├── ex2_paralel_background.md ← agenti in paralel si background
│   │   ├── ex3_worktrees.md        ← izolare cu git worktrees
│   │   └── ex4_task_tracking.md    ← TaskCreate/TaskUpdate explicit
│   ├── ex1_fan_out/                ← multi-agent exercitii (din nivelul anterior)
│   ├── ex2_hierarhic/
│   ├── ex3_specialist_panel/
│   ├── ex4_a2a_loop/
│   └── shared/
└── README.md
```

**Nota:** `ex1_fan_out/` ... `ex4_a2a_loop/` sunt exercitii multi-agent
din sesiunea precedenta — acum organizate la Nivel 7.

## Concepte acoperite

| Feature | Exercitiu | Descriere |
|---------|-----------|-----------|
| Agent tool | Ex 1 | lanseaza sub-agenti |
| Explore agent type | Ex 1 | explorat rapid codebase |
| Plan agent type | Ex 1 | planificare arhitectura |
| Background agents | Ex 2 | run_in_background=True |
| Agenti in paralel | Ex 2 | mai multi simultan |
| Worktrees (EnterWorktree) | Ex 3 | branch git separat per agent |
| Izolare totala | Ex 3 | agentii nu se interfereaza |
| TaskCreate/TaskUpdate | Ex 4 | tracking progres explicit |
| TaskList/TaskGet | Ex 4 | monitorizare task-uri |

---

## Ex 1 — Sub-agenti: bazele

> Citeste `exercitii/src/ex1_subagenti.md`

**Prompt de start:**
```
Lanseaza un agent Explore care sa gaseasca toate functiile din proiect
si sa le grupeze pe fisiere.
```

---

## Ex 2 — Agenti in paralel si background

> Citeste `exercitii/src/ex2_paralel_background.md`

**Prompt de start:**
```
Lanseaza 3 agenti in paralel care analizeaza calculator.py,
todo_manager.py si test_calculator.py. Sintetizeaza la final.
```

---

## Ex 3 — Worktrees: izolare

> Citeste `exercitii/src/ex3_worktrees.md`

**Prerequisit:** Repo git initializat
```bash
cd C:/Workspace/AI_Learning && git init && git add . && git commit -m "initial"
```

**Prompt de start:**
```
Folosind worktrees, lanseaza doi agenti in paralel:
- Agent A: adauga type hints la calculator.py
- Agent B: adauga docstrings la calculator.py
Merge rezultatele la final.
```

---

## Ex 4 — Task tracking explicit

> Citeste `exercitii/src/ex4_task_tracking.md`

**Prompt de start:**
```
Creeaza task-uri pentru audit-ul nivel1/exercitii/src/:
1. Analizeaza calculator.py
2. Analizeaza todo_manager.py
3. Verifica testele
Marcheaza fiecare task ca in_progress / completed pe masura ce lucrezi.
```

---

## Diferenta fata de Nivel 5 (Skills/Agents)

| Nivel 5 | Nivel 6 |
|---------|---------|
| Agent Definition (personalitate) | Agent tool (lansare dinamica) |
| Exista in `.claude/agents/` | Creat in conversatie |
| Reutilizabil | Specific task-ului curent |
| System prompt fix | Prompt dinamic |

---

## Reset
```bash
python reset.py 6
```
