# Nivelul 5 — Skills + Agent Definitions

Invata sa creezi comenzi custom (slash commands) si agenti cu personalitate proprie.

## Structura
```
nivel5/
├── exercitii/
│   └── src/
│       ├── ex1_skills.md
│       └── ex2_agent_definitions.md
└── README.md

# Fisierele reale se creeaza in:
.claude/skills/           ← skills (slash commands)
.claude/agents/           ← agent definitions
```

## Concepte acoperite

| Feature | Exercitiu | Descriere |
|---------|-----------|-----------|
| Skills (.claude/skills/) | Ex 1 | slash commands custom |
| /reset-nivel skill | Ex 1 | exemplu skill practic (existent) |
| Agent definitions | Ex 2 | agenti custom persistenti |
| Agent cu system prompt | Ex 2 | personalitate definita |
| Agent cu tools restrictionate | Ex 2 | permisiuni per agent |

---

## Ex 1 — Skills (Slash Commands Custom)

### Ce este un skill

Un skill = fisier `.md` in `.claude/skills/` care defineste o comanda `/nume`.
Cand scrii `/nume argument`, Claude primeste skill-ul ca instructiuni si executa.

### Skill existent: /reset-nivel

Fisier: `.claude/skills/reset-nivel.md`

```markdown
# reset-nivel

Reseteaza exercitiile unui nivel la starea initiala.

## Utilizare
/reset-nivel 1        # reseteaza nivel 1
/reset-nivel all      # reseteaza toate nivelurile

## Instructiuni
1. Citeste argumentul primit (numarul nivelului sau "all")
2. Ruleaza: `python reset.py <argument>` din C:/Workspace/AI_Learning
3. Confirma ce a fost resetat
```

**Testeaza acum:** Scrie `/reset-nivel 1` (va reseta exercitiile nivel1).

---

### Exercitiu A — Creeaza skill /audit-nivel

> Spune lui Claude: "Creeaza un skill /audit-nivel care verifica daca exercitiile
> unui nivel sunt complete (fisierele exista, testele trec)"

**Locatie:** `.claude/skills/audit-nivel.md`

Structura unui skill:
```markdown
# [nume-skill]

[Descriere scurta — ce face]

## Utilizare
/[nume-skill] [argumente]

## Instructiuni
[Ce trebuie sa faca Claude pas cu pas]
[Foloseste $ARGUMENTS pentru argumentele primite]
```

---

### Exercitiu B — Creeaza skill /explain-tool

> Creeaza un skill care explica un tool Claude Code:
> `/explain-tool WebFetch` → explicatie detaliata cu exemple

---

### Reguli pentru skills

1. Fisierul `.md` trebuie sa fie in `.claude/skills/`
2. Numele fisierului = numele comenzii (fara slash)
3. Skill-ul e incarcat automat — nu trebuie restart
4. `$ARGUMENTS` = tot ce scrii dupa `/skill-name`
5. Skills sunt per-proiect (`.claude/skills/`) sau globale (`~/.claude/skills/`)

---

## Ex 2 — Agent Definitions

### Ce este un Agent Definition

Un agent definition = fisier `.md` in `.claude/agents/` care defineste
un agent cu personalitate, specializare si tools proprii.

Diferenta fata de `Agent(subagent_type="explore")`:
- Agent Definition are **un system prompt fix** (personalitate persistenta)
- Poate fi **restrictionat** la anumite tools
- E **reutilizabil** in orice conversatie

### Structura unui Agent Definition

Fisier: `.claude/agents/code-reviewer.md`

```markdown
---
name: code-reviewer
description: Reviews Python code for quality, security, and best practices
tools: Read, Glob, Grep
---

Esti un code reviewer expert in Python.
Verifici urmatoarele aspecte:
1. **Corectitudine**: logica e corecta?
2. **Securitate**: exista SQL injection, path traversal, etc.?
3. **Stil**: PEP 8, type hints, docstrings?
4. **Testabilitate**: codul e usor de testat?

Raporteaza problemele in format:
- [CRITICAL] Descriere problema + linie
- [WARNING] Descriere problema + linie
- [SUGGESTION] Imbunatatire optionala

Fii constructiv, nu critic. Explica DE CE e o problema.
```

**Frontmatter important:**
- `name`: cum il apelezi
- `description`: ajuta Claude sa stie cand sa-l foloseasca
- `tools`: lista de tools permise (optional — default: toate)

---

### Exercitiu A — Creeaza agent code-reviewer

> Spune lui Claude: "Creeaza un agent definition pentru un code reviewer
> care poate folosi doar Read, Glob, Grep (nu poate modifica fisiere)"

**Locatie:** `.claude/agents/code-reviewer.md`

Dupa creare, testeaza:
```
Foloseste agentul code-reviewer sa verifice calculator.py
```

---

### Exercitiu B — Creeaza agent todo-manager

> Agent specializat care stie tot despre schema todos din proiect:

```markdown
---
name: todo-expert
description: Expert in gestionarea todos din proiectul AI_Learning
tools: Read, Write, Edit, Bash
---

Esti un expert in todo_manager.py din AI_Learning.
Stii ca:
- Todos sunt stocate in nivel1/exercitii/data/todos.json
- Schema: {"todos": [{"id": int, "task": str, "done": bool}]}
- Functiile disponibile: adauga_todo, marcheaza_completat, sterge_todo

Cand ti se cere sa gestionezi todos, folosesti aceste functii.
Verifici intotdeauna ca fisierul JSON e valid dupa modificari.
```

---

### Diferenta Skills vs Agent Definitions

| Skills | Agent Definitions |
|--------|------------------|
| `/skill-name` in conversatie | `Agent(subagent_type="name")` |
| Claude principal executa | Sub-agent separat cu context propriu |
| Instructiuni simple | System prompt complet |
| Nu are tools restrictionate | Tools definite in frontmatter |
| Bun pentru task-uri simple | Bun pentru specializare profunda |

---

## Reset
```bash
python reset.py 5
```
