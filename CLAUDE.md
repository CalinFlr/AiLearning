# AI Learning SDK — Volume 2

Continuarea AI_Learning (Vol 1). Trecerea de la Claude Code CLI la Agent SDK programatic.

## Scop
Construiesti agenti Python care ruleaza **fara tine in conversatie**.
`python script.py` — agentul ruleaza singur, face tool calls, returneaza rezultat.

## Structura
```
AI_Learning_SDK/
├── CLAUDE.md          ← acest fisier
├── nivel1/            ← Setup + primul agent rulabil
│   ├── src/           ← scripturi Python
│   └── scripts/       ← scripturi helper
├── nivel2/            ← Tools si Permissions
├── nivel3/            ← Sessions si Context
├── nivel4/            ← Multi-agent cu Subagents
├── nivel5/            ← Hooks in SDK
├── nivel6/            ← MCP in SDK
└── nivel7/            ← Production Patterns
```

## Referinte Vol 1
Fisierele din Vol 1 se refolosesc prin path absolut:
- `C:/Workspace/AI_Learning/nivel1/exercitii/src/calculator.py`
- `C:/Workspace/AI_Learning/nivel1/exercitii/src/todo_manager.py`
- `C:/Workspace/AI_Learning/nivel7/exercitii/data/todos.db`

## Pattern de baza
```python
import asyncio
from claude_code_sdk import query, ClaudeCodeOptions

async def main():
    async for message in query(
        prompt="...",
        options=ClaudeCodeOptions(allowed_tools=["Read", "Bash"])
    ):
        print(message)

asyncio.run(main())
```

## Utilizator
Calin invata Agent SDK dupa ce a terminat Vol 1 (Claude Code CLI).
Cunoaste deja: tools, hooks, agenti, worktrees, MCP.
Raspunsuri concise, exercitii practice.
