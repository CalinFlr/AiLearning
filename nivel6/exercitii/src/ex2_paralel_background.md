# Ex 2 — Agenti in paralel si background

## Agenti in paralel

Cand lansezi mai multi agenti in **acelasi mesaj** (nu secvential),
ei ruleaza simultan — reducand timpul total.

### Exercitiu — Analiza paralela

> Spune lui Claude:
```
Lanseaza 3 agenti in paralel, fiecare analizand un fisier:
- Agent 1: calculator.py — ce functii are, sunt testate?
- Agent 2: todo_manager.py — ce functii are, are validare?
- Agent 3: test_calculator.py — ce acoperire au testele?

Sintetizeaza rezultatele la final.
```

**Ce se intampla:**
1. Claude lanseaza Agent 1, Agent 2, Agent 3 simultan
2. Fiecare ruleaza independent
3. Cand toate termina, Claude sintetizeaza

**Nota tehnica:** Claude trimite toate cele 3 tool calls intr-un singur raspuns.
In Vol 2 (SDK), asta se face cu `asyncio.gather()`.

---

## Background agents

`run_in_background=True` permite lui Claude sa lanseze un agent
si sa continue conversatia fara sa astepte.

### Exercitiu — Agent background

> Spune lui Claude:
```
Lanseaza in background un agent care sa faca un audit complet
al proiectului AI_Learning (toate fisierele .py si .md).
In timp ce el lucreaza, explica-mi ce face Plan Mode.
```

**Ce se intampla:**
1. Agent pornit in background
2. Claude iti explica Plan Mode (fara sa astepte agentul)
3. Cand agentul termina → Claude primeste notificare
4. Claude raporteaza rezultatele auditului

---

## Pattern: Orchestrator + Workeri

```
Claude principal (orchestrator)
  |
  ├── Agent 1 (worker): citeste + analizeaza
  ├── Agent 2 (worker): scrie cod
  └── Agent 3 (worker): face review
```

**Reguli:**
- Orchestratorul coordoneaza si sintetizeaza
- Workerii executa sarcini specifice
- Fiecare worker primeste context complet in prompt

### Exercitiu — Orchestrator simplu

> Spune lui Claude:
```
Fa un workflow in 3 pasi pentru a imbunatati calculator.py:
1. Agent Explore: analizeaza si listeaza problemele
2. Agent general: implementeaza fix-urile pentru problemele gasite
3. Agent Explore: verifica ca fix-urile nu au introdus probleme noi

Asteapta fiecare agent sa termine inainte de urmatorul.
```

---

## Diferenta: secvential vs paralel

| Secvential | Paralel |
|-----------|---------|
| Agent 1 → Agent 2 → Agent 3 | Agent 1 + Agent 2 + Agent 3 simultan |
| Rezultatul unui agent alimenteaza urmatorul | Agentii sunt independenti |
| Mai lent | Mai rapid |
| Bun cand ordinea conteaza | Bun cand sarcinile sunt independente |
