# AI Learning — Claude Code Workspace

Proiect de practica structurat pe 9 niveluri pentru invatarea Claude Code.

## Cum functioneaza
Fiecare nivel are:
- `README.md` — explica exercitiile si ce inveti
- `exercitii/` — aici lucrezi, poti modifica orice
- `_original/` — backup, nu modifica niciodata

## Reset
```bash
python reset.py 1      # reseteaza nivel 1
python reset.py all    # reseteaza toate nivelurile
```

## Niveluri

| Nivel | Subiect | Nou fata de sesiunea anterioara |
|-------|---------|--------------------------------|
| [nivel1](nivel1/README.md) | Tools de baza + WebFetch + WebSearch + Monitor + AskUser | WebFetch, WebSearch, Monitor, AskUser |
| [nivel2](nivel2/README.md) | Memory + Sessions + /compact | Sessions resume/fork, /compact |
| [nivel3](nivel3/README.md) | Permissions + Plan Mode | Tot nou |
| [nivel4](nivel4/README.md) | Hooks & Automation | Hook types noi (SessionStart, PreCompact etc.) |
| [nivel5](nivel5/README.md) | Skills + Agent Definitions | Agent Definitions |
| [nivel6](nivel6/README.md) | Sub-agenti + Worktrees + Tasks | Worktrees, TaskCreate explicit |
| [nivel7](nivel7/README.md) | Multi-agent Workflows | - (documentat din sesiunea anterioara) |
| [nivel8](nivel8/README.md) | MCP Servers | ListMcpResourcesTool, al doilea server |
| [nivel9](nivel9/README.md) | Schedule + Remote Triggers | - (documentat din sesiunea anterioara) |

## Roadmap complet
Vezi [`_learning_path.md`](_learning_path.md) pentru toate feature-urile si statusul lor.

## Volume 2 (urmator)
Claude Agent SDK — vezi [`_vol2/README.md`](_vol2/README.md).
Workspace separat: `C:/Workspace/AI_Learning_SDK/`
