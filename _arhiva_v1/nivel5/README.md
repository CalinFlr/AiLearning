# Nivelul 5 — Agenti & Sub-agenti

De la basic la avansat.

---

## BASIC — Ce este un agent?

Un agent = Claude care primeste un task, are acces la tools, si lucreaza autonom pana termina.

**Claude principal** poate lansa **sub-agenti** folosind `Agent tool`.
Sub-agentii sunt independenti — au propriul context, propriile tools, nu vad conversatia ta.

### Tipuri de agenti specializati
| Tip | Specializare | Cand il folosesti |
|-----|-------------|-------------------|
| `general-purpose` | Orice task complex | Default, research, cod |
| `Explore` | Explorare rapida codebase | Cauti fisiere, pattern-uri |
| `Plan` | Arhitectura, planificare | Inainte de implementare complexa |

### Exercitiu B1 — Agent simplu
> "Lanseaza un agent care sa citeasca toate fisierele Python si sa imi faca un rezumat"

---

## INTERMEDIATE — Agenti specializati si context

### Cum ii dai context unui agent
Agentul nu vede conversatia ta. Tot ce stie vine din **prompt-ul** pe care i-l dai.
Prompt bun = agent eficient. Prompt vag = agent care ghiceste.

```
Agent(
  prompt: "Citeste fisierul X, cauta Y, raporteaza Z.
           Context: suntem in proiectul AI_Learning, 
           structura e nivel1/exercitii/src/"
)
```

### Exercitiu I1 — Agent Explore
> "Foloseste un agent Explore sa gaseasca toate functiile definite in proiect"

### Exercitiu I2 — Agenti in paralel
> "Lanseaza 2 agenti in acelasi timp: unul analizeaza calculator.py, altul analizeaza analiza.py"

### Background agents
Agentii pot rula **in background** — tu continui sa lucrezi, ei iti raporteaza cand termina.

---

## ADVANCED — Orchestrator + Workeri

### Pattern-ul Orchestrator
```
Claude principal (orchestrator)
├── Agent 1 → cerceteaza problema
├── Agent 2 → scrie codul
├── Agent 3 → face review
└── Agent 4 → ruleaza testele
```

Orchestratorul coordoneaza, nu executa. Workerii executa, nu decid.

### Worktrees — izolare totala
Agentii pot lucra pe **branch-uri git separate** — nu se interfereaza intre ei.
```
Agent A → branch feature-X → modifica fisiere
Agent B → branch feature-Y → modifica aceleasi fisiere
         → merge la final
```

### Exercitiu A1 — Orchestrator simplu
> "Fa un workflow: un agent analizeaza codul, altul propune imbunatatiri, altul le implementeaza"

### Exercitiu A2 — Agenti in paralel cu raportare
> "Lanseaza 3 agenti in paralel care analizeaza fiecare fisier Python si sintetizeaza rezultatele"

---

## Reset
```bash
python reset.py 5
```
