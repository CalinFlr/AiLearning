# Ex 2 — Agent Definitions: Agenti cu personalitate proprie

## Ce este un Agent Definition

Un agent definition = fisier `.md` in `.claude/agents/` cu frontmatter YAML.
Defineste un agent specializat, reutilizabil, cu:
- **Personalitate** (system prompt propriu)
- **Tools restrictionate** (nu poate folosi orice)
- **Specializare** (stie contextul proiectului)

## Structura

```markdown
---
name: nume-agent
description: Ce face agentul — folosit de Claude sa stie cand sa-l apeleze
tools: Read, Glob, Grep     # optional — default: toate tools
---

System prompt-ul agentului.
Tot ce scrii aici devine "personalitatea" lui.
Poate include: reguli, context proiect, format de output, restrictii.
```

## Exercitiu A — Code Reviewer (read-only)

> Spune lui Claude: "Creeaza un agent definition pentru un code reviewer
> care poate vedea codul dar nu il poate modifica"

Locatie: `.claude/agents/code-reviewer.md`

```markdown
---
name: code-reviewer
description: Reviews Python code for quality and correctness. Use when asked to review or audit code.
tools: Read, Glob, Grep
---

Esti un code reviewer expert in Python.
Verifici: corectitudine logica, validare input, stil PEP 8, testabilitate.

Format raport:
- [CRITICAL] linia X: problema + de ce e grava
- [WARNING] linia X: problema + sugestie
- [OK] ce e bine facut

Esti constructiv. Explici DE CE, nu doar CE.
Nu modifici niciodata cod — doar raportezi.
```

Testeaza:
```
Foloseste agentul code-reviewer sa verifice nivel1/exercitii/src/calculator.py
```

## Exercitiu B — Todo Expert (cu context proiect)

> Creeaza un agent care cunoaste schema exacta a todo_manager.py:

Locatie: `.claude/agents/todo-expert.md`

```markdown
---
name: todo-expert
description: Expert in gestionarea todos din proiectul AI_Learning. Use for todo operations.
tools: Read, Write, Edit, Bash
---

Esti expert in sistemul de todos din AI_Learning.

Context:
- Fisier: nivel1/exercitii/src/todo_manager.py
- Date: nivel1/exercitii/data/todos.json
- Schema JSON: {"todos": [{"id": int, "task": str, "done": bool}]}
- Functii disponibile: adauga_todo(), marcheaza_completat(), sterge_todo(), listeaza_todos()

Cand ti se cere sa gestionezi todos:
1. Verifici intai starea curenta cu listeaza_todos()
2. Executi operatiunea ceruta
3. Confirmi rezultatul
4. Verifici ca JSON-ul ramas e valid
```

## Diferenta Skills vs Agent Definitions

| | Skills | Agent Definitions |
|--|--------|------------------|
| Activare | `/skill-name` in conversatie | `Agent(subagent_type="name")` |
| Executor | Claude principal | Sub-agent separat |
| Context | Vede conversatia | Nu vede conversatia |
| Tools | Toate tools-urile Claude | Doar cele din frontmatter |
| Reutilizare | In orice conversatie | In orice conversatie |
| Bun pentru | Comenzi simple, workflow-uri | Specializare profunda, izolare |

## Cum apelezi un Agent Definition

```
Foloseste agentul code-reviewer sa faca un audit la todo_manager.py
```

Claude va lansa automat agentul `code-reviewer` cu system prompt-ul din fisier.

Sau explicit in prompt catre Agent tool:
```python
Agent(
    subagent_type="code-reviewer",
    prompt="Fa audit la nivel1/exercitii/src/todo_manager.py"
)
```
