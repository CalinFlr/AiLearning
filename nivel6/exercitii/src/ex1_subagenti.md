# Ex 1 — Sub-agenti: Bazele

## Ce inveti

`Agent tool` lanseaza un sub-agent independent:
- Are propriul context (nu vede conversatia ta)
- Are tools proprii (definite de tine)
- Returneaza un singur mesaj final cu rezultatul

## Tipuri de agenti specializati

| Tip | Specializare | Cand il folosesti |
|-----|-------------|-------------------|
| `general-purpose` | Orice task complex | Default |
| `Explore` | Explorare rapida codebase | Cauti fisiere, pattern-uri |
| `Plan` | Arhitectura, planificare | Inainte de implementare |
| `claude-code-guide` | Intrebari despre Claude Code | Documentatie, features |

## Exercitiu A — Agent simplu

> Spune lui Claude:
```
Lanseaza un agent care sa citeasca toate fisierele Python din nivel1/exercitii/src/
si sa imi faca un rezumat al functionalitatii fiecaruia.
```

**Ce observi:**
- Claude lanseaza un Agent
- Sub-agentul are Read, Glob, Grep tools
- Returneaza rezumatul
- Claude principal sintetizeaza si iti prezinta

## Exercitiu B — Agent Explore

> Spune lui Claude:
```
Foloseste un agent de tip Explore sa gaseasca toate functiile definite
in proiect (toate fisierele .py) si sa le grupeze pe fisiere.
```

Agentul `Explore` e optimizat pentru cautare rapida.

## Exercitiu C — Prompt bun vs prompt vag

Testeaza diferenta:

**Prompt vag:**
```
Analizeaza codul
```

**Prompt bun:**
```
Analizeaza nivel1/exercitii/src/calculator.py.
Cauta: functii nedefinite, lipsuri de validare, lipsa type hints.
Raporteaza format: [PROBLEMA] linia X: descriere
Context: proiect educational Python, nivel incepator.
```

**Lectie:** Sub-agentul nu vede conversatia. Tot ce stie = prompt-ul.

## Cum arata un Agent() call

```python
Agent(
    description="Analizeaza calculator.py pentru probleme",
    prompt="""Citeste C:/Workspace/AI_Learning/nivel1/exercitii/src/calculator.py.
    Gaseste: functii fara validare input, lipsuri type hints.
    Raporteaza: lista numerotata de probleme cu numarul liniei.""",
    subagent_type="Explore"  # optional
)
```

## Ce NU poate face un sub-agent

- Nu poate lansa alti sub-agenti
- Nu vede conversatia principala
- Nu poate comunica cu alti sub-agenti direct
- Nu poate fi "intrerupt" dupa lansare
