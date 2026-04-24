# Volume 2 — Claude Agent SDK

Continuarea Volume 1 (Claude Code CLI). Trecerea de la interactiv la programatic.

---

## Contextul — De ce Volume 2 separat?

Volume 1 = Claude Code CLI = **tu esti in conversatie**, Claude lucreaza cu tine.
Volume 2 = Claude Agent SDK = **scriptul tau ruleaza**, Claude lucreaza fara tine.

Sunt doua paradigme fundamental diferite:

| | Volume 1 (CLI) | Volume 2 (SDK) |
|--|----------------|----------------|
| Cum rulezi | Tip in terminal | `python script.py` |
| Cine orchestreaza | Tu + Claude interactiv | Codul tau Python/TS |
| Tools disponibile | Read/Write/Bash/etc | Aceleasi tools |
| Tool loop | Automat | Automat |
| Bun pentru | Development interactiv | CI/CD, productie, automatizare |
| Necesita | Claude Code instalat | `pip install claude-agent-sdk` + API key |

---

## Tabloul complet al ecosistemului

```
                    ANTHROPIC API (HTTP raw)
                           |
              +------------+------------+
              |                         |
        Claude Code CLI           Agent SDK
        (Volume 1)               (Volume 2)
        Interactiv               Programatic
        Tu esti prezent          Ruleaza singur
              |                         |
              |              +----------+----------+
              |              |          |           |
              |           LangGraph  AutoGen    CrewAI
              |           (framework  (framework  (framework
              |            peste SDK)  peste SDK)  peste SDK)
              |
        MCP Servers
        Schedule/Cron
        Remote Triggers
```

### Anthropic API (raw)
- HTTP calls directe catre api.anthropic.com
- Tu implementezi tool loop-ul manual
- Cel mai flexibil, cel mai mult cod de scris
- Nu are tools built-in (Read/Write/Bash etc.)

### Agent SDK
- "Claude Code ca librarie Python/TypeScript"
- Acelasi tools ca CLI (Read, Write, Bash, Glob, Grep, WebFetch, Agent...)
- Tool loop automat — nu scrii tu
- Multi-agent cu subagents prin cod
- `async for message in query(prompt="...", options=...)`

### LangGraph / AutoGen / CrewAI
- Framework-uri construite PESTE API-uri (Anthropic, OpenAI, etc.)
- Ofera abstractii: graph-uri de agenti, state machines, rol management
- Mai putin cod pentru pattern-uri comune
- Mai putin control granular
- Nu au tools built-in ca Agent SDK — tu le definesti

---

## De ce Agent SDK si nu LangGraph?

| Criteriu | Agent SDK | LangGraph |
|----------|-----------|-----------|
| Tools Claude (Read/Write/Bash) | Built-in | Trebuie definite manual |
| Complexitate setup | Mica | Medie |
| Flexibilitate | Mare | Mare |
| Abstractii pentru grafuri | Nu | Da |
| Multi-agent | Da (subagents) | Da (nodes) |
| Vendor lock-in | Anthropic | Partial (multi-model) |
| Bun pentru | Cod + fisiere | Workflow-uri complexe |

**Concluzie:** Daca lucrezi cu cod si fisiere, Agent SDK e mai natural.
Daca construiesti workflow-uri complexe cu state, LangGraph e mai potrivit.

---

## Structura Volume 2

```
Nivel 1 — Setup + primul agent SDK rulabil
  pip install claude-agent-sdk
  API key setup
  Primul query() care ruleaza singur
  Intelegere async/await

Nivel 2 — Tools si Permissions
  allowed_tools: care tools are agentul
  Permissions programatice
  Tool hooks in SDK

Nivel 3 — Sessions si Context
  Persistenta contextului intre rulari
  Resume sessions
  Fork sessions
  CLAUDE.md in SDK context

Nivel 4 — Multi-agent cu Subagents
  Replicam Ex 1-4 din Vol 1 Nivel 6-7
  dar ca scripturi Python rulabile
  Fan-out in paralel cu asyncio
  A2A prin fisiere (acelasi pattern)
  Loop cu conditie (Developer <-> Reviewer)

Nivel 5 — Hooks in SDK
  PreToolUse, PostToolUse programatic
  Interceptare si modificare tool calls
  Logging, monitoring, guardrails

Nivel 6 — MCP in SDK
  Conectare MCP servers din cod
  SQLite, filesystem, browser
  Custom MCP server scris de tine

Nivel 7 — Production Patterns
  Error handling si retry logic
  Timeouts si cancellation
  Logging structurat
  CI/CD integration (GitHub Actions)
  Cost monitoring
  Rate limiting
```

---

## Refolosire din Volume 1

Volume 2 refoloseste codul din Volume 1:
- `nivel1/exercitii/src/` — calculator.py, todo_manager.py, test_calculator.py
- `nivel7/exercitii/data/todos.db` — baza de date SQLite
- Pattern-urile de agenti din nivel6 (Fan-out, A2A) — reimplementate ca scripturi

**Workspace:** `C:/Workspace/AI_Learning_SDK/` (separat de Vol 1)
Referencie fisiere din Vol 1 prin path absolut.

---

## Diferenta cheie fata de ce am facut in Vol 1

In Vol 1 (nivel 6, Ex 4 — A2A Loop):
```
Tu (conversatie) → eu orchestrez → lansez agenti → raportez tie
                   ↑
                   orchestratorul NU e un fisier rulabil
```

In Vol 2 (acelasi scenariu):
```python
# orchestrator.py — RULABIL: python orchestrator.py
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions, AgentDefinition

async def main():
    # Faza 1: Architect
    design = ""
    async for msg in query(
        prompt="Analizeaza todo_manager.py si propune design pentru sterge_todo()",
        options=ClaudeAgentOptions(allowed_tools=["Read", "Glob"])
    ):
        design += str(msg)

    # Faza 2: Developer (citeste design-ul)
    async for msg in query(
        prompt=f"Implementeaza conform acestui design: {design}",
        options=ClaudeAgentOptions(allowed_tools=["Read", "Edit", "Write"])
    ):
        pass

    # ... etc

asyncio.run(main())
```

Acesta e un orchestrator CU ADEVARAT executabil — nu depinde de tine in conversatie.
