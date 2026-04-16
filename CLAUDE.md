# AI Learning — Claude Code Workspace

Proiect de practica pentru invatarea Claude Code, structurat pe 9 niveluri.

## Scop
Fiecare nivel are exercitii practice care demonstreaza capabilitatile Claude Code.
Utilizatorul invata prin practica directa, nu teorie.

## Structura proiectului
```
AI_Learning/
├── CLAUDE.md                  ← acest fisier (citit automat de Claude)
├── README.md                  ← index general cu status niveluri
├── _learning_path.md          ← roadmap complet cu toate feature-urile
├── _vol2/README.md            ← roadmap Volume 2 (Agent SDK)
├── _arhiva_v1/                ← backup continut sesiunea anterioara
├── reset.py                   ← reseteaza exercitiile la starea initiala
├── .mcp.json                  ← MCP server SQLite (todos-sqlite)
├── .claude/
│   ├── settings.json          ← hooks la nivel de proiect + enableAllProjectMcpServers
│   ├── skills/
│   │   └── reset-nivel.md     ← skill custom /reset-nivel
│   └── agents/                ← agent definitions (gol, se populeaza la nivel5)
├── nivel1/                    ← Tools de baza + WebFetch/WebSearch + Monitor + AskUser
├── nivel2/                    ← Memory + Sessions + /compact
├── nivel3/                    ← Permissions + Plan Mode
├── nivel4/                    ← Hooks & Automation
├── nivel5/                    ← Skills + Agent Definitions
├── nivel6/                    ← Sub-agenti + Worktrees + Tasks
├── nivel7/                    ← Multi-agent Workflows
├── nivel8/                    ← MCP Servers
└── nivel9/                    ← Schedule + Remote Triggers
```

Fiecare nivel contine:
- `README.md` — explica exercitiile si ce inveti
- `exercitii/` — directorul de lucru (se modifica)
- `_original/` — backup curat (nu se modifica niciodata)

## Comenzi utile
```bash
# Reseteaza un nivel la starea initiala
python reset.py 1

# Reseteaza toate nivelurile
python reset.py all

# Ruleaza exercitii nivel 1
python nivel1/exercitii/src/calculator.py
python nivel1/exercitii/scripts/analiza.py

# Ruleaza testele nivel 1
python -m pytest nivel1/exercitii/src/test_calculator.py
```

## Skills disponibile
```
/reset-nivel 1     # reseteaza exercitiile unui nivel
/reset-nivel all   # reseteaza toate nivelurile
```

## Hooks active
| Hook | Nivel | Event | Actiune |
|------|-------|-------|---------|
| Test runner | Proiect | PostToolUse (Edit\|Write) | Ruleaza automat testele dupa editare Python |
| "Gata sefu'" | Global | Stop | Afiseaza mesaj cand Claude termina |

## Ierarhia settings
```
~/.claude/settings.json                  ← global (toate proiectele)
AI_Learning/.claude/settings.json        ← proiect (doar AI_Learning)
AI_Learning/.claude/settings.local.json  ← local personal (nu in git)
```

## Conventii
- Codul e in Python
- Fisierele de date sunt JSON in `data/`
- Fisierele de exercitii documentatie sunt `.md` in `exercitii/src/`
- Codul Python de exercitii este `.py` in `exercitii/src/`
- `_original/` nu se modifica niciodata — e sursa de adevar pentru reset
- Skills noi se adauga in `.claude/skills/`
- Agent Definitions se adauga in `.claude/agents/`
- Hooks specifice proiectului se adauga in `.claude/settings.json`

## Utilizator
Calin invata Claude Code nivel cu nivel, prin practica directa.
Prefer exercitii practice, nu teorie lunga. Raspunsuri concise.
