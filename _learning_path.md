# Learning Path — Volume 1 (Claude Code CLI)

Ordinea corecta pedagogica. Fiecare nivel construieste pe cel anterior.

**Status reconstructie:** COMPLETA — toate 9 nivelele au README + exercitii.
Ultima actualizare: 2026-04-16

---

## Nivel 1 — Tools de baza + Web + Monitor

**Ce inveti:** cum interactionezi cu Claude Code la nivel de tools.

| Tool | Descriere | Status |
|------|-----------|--------|
| Glob | Gaseste fisiere dupa pattern | din _arhiva_v1/nivel1 |
| Grep | Cauta continut in fisiere | din _arhiva_v1/nivel1 |
| Read | Citeste fisiere | din _arhiva_v1/nivel1 |
| Edit | Modifica fisiere (diff) | din _arhiva_v1/nivel1 |
| Write | Creaza fisiere noi | din _arhiva_v1/nivel1 |
| Bash | Ruleaza comenzi shell | din _arhiva_v1/nivel1 |
| WebFetch | Fetch URL-uri si pagini web | ex5_webfetch.md |
| WebSearch | Cauta pe web | ex6_websearch.md |
| Monitor | Urmareste procese background | ex7_monitor.md |
| AskUserQuestion | Pune intrebari cu optiuni utilizatorului | ex8_ask_user.md |

**Exercitii din arhiva:** calculator.py, todo_manager.py, analiza.py
**Exercitii noi:** ex5_webfetch.md, ex6_websearch.md, ex7_monitor.md, ex8_ask_user.md, background_task.py

---

## Nivel 2 — Memory + Context + Sessions

**Ce inveti:** cum Claude isi aminteste lucruri si cum persisti contextul.

| Feature | Descriere | Status |
|---------|-----------|--------|
| Memory types | user/feedback/project/reference | din _arhiva_v1/nivel2 |
| MEMORY.md index | indexul memoriei | din _arhiva_v1/nivel2 |
| CLAUDE.md | context auto-incarcat | din _arhiva_v1/nivel2 |
| Sessions resume | reia o sesiune anterioara | ex5_sessions.md |
| Sessions fork | copiaza o sesiune | ex5_sessions.md |
| /compact manual | comprima contextul manual | ex5_sessions.md |

---

## Nivel 3 — Permissions + Plan Mode

**Ce inveti:** controlul fin al ce poate Claude sa faca si cum planifica.

| Feature | Descriere | Status |
|---------|-----------|--------|
| Settings hierarchy | user > project > local | din _arhiva_v1/nivel3 |
| allow/deny/ask rules | permisiuni granulare | extins |
| defaultMode | acceptEdits/auto/plan/dontAsk | nivel3/README.md |
| additionalDirectories | directoare extra permise | nivel3/README.md |
| Plan Mode (EnterPlanMode) | Claude propune plan, tu aprobi | nivel3/README.md |
| Auto mode | ruleaza fara confirmare | nivel3/README.md |

---

## Nivel 4 — Hooks & Automation

**Ce inveti:** automatizare la evenimente Claude Code.

| Feature | Descriere | Status |
|---------|-----------|--------|
| PostToolUse hook | dupa editare fisiere | din _arhiva_v1/nivel3 |
| PreToolUse hook | inainte de tool | din _arhiva_v1/nivel3 |
| Stop hook | cand Claude termina | din _arhiva_v1/nivel3 |
| Hook types: command | comanda shell | din _arhiva_v1/nivel3 |
| Hook types: prompt | evaluare LLM | din _arhiva_v1/nivel3 |
| Hook types: agent | agent verifier | din _arhiva_v1/nivel3 |
| TaskCreated hook | cand se creeaza un task | ex4_new_hook_types.md |
| TaskCompleted hook | cand se completeaza un task | ex4_new_hook_types.md |
| SubagentStart hook | cand porneste un sub-agent | ex4_new_hook_types.md |
| SubagentStop hook | cand termina un sub-agent | ex4_new_hook_types.md |
| FileChanged hook | cand se modifica un fisier | ex4_new_hook_types.md |
| SessionStart hook | la inceputul sesiunii | nivel4/README.md |

---

## Nivel 5 — Skills + Agent Definitions

**Ce inveti:** comenzi custom si agenti cu personalitate proprie.

| Feature | Descriere | Status |
|---------|-----------|--------|
| Skills (.claude/skills/) | slash commands custom | din _arhiva_v1 (nivel4 skills) |
| /reset-nivel skill | exemplu skill practic | din _arhiva_v1 |
| Agent definitions (.claude/agents/) | agenti custom persistenti | nivel5/README.md |
| Agent cu system prompt propriu | personalitate definita | nivel5/README.md |
| Agent cu tools restrictionate | permisiuni per agent | nivel5/README.md |

**Nota:** nivel4 din arhiva (Skills) muta la nivel5 in noua structura.

---

## Nivel 6 — Sub-agenti + Worktrees + Tasks

**Ce inveti:** delegarea muncii la agenti si izolarea lor.

| Feature | Descriere | Status |
|---------|-----------|--------|
| Agent tool | lanseaza sub-agenti | din _arhiva_v1/nivel5 |
| Explore agent type | explorat rapid codebase | din _arhiva_v1/nivel5 |
| Plan agent type | planificare arhitectura | din _arhiva_v1/nivel5 |
| Background agents | run_in_background=True | din _arhiva_v1/nivel5 |
| Agenti in paralel | mai multi simultan | din _arhiva_v1/nivel5 |
| Worktrees (EnterWorktree) | branch git separat per agent | ex3_worktrees.md |
| Izolare totala cu worktree | agenti nu se interfereaza | ex3_worktrees.md |
| TaskCreate/TaskUpdate | tracking progres task-uri | ex4_task_tracking.md |
| TaskList/TaskGet | monitorizare task-uri | ex4_task_tracking.md |

---

## Nivel 7 — Multi-agent Workflows

**Ce inveti:** sisteme complexe de agenti care colaboreaza.

| Feature | Descriere | Status |
|---------|-----------|--------|
| Fan-out / Fan-in | paralel + sinteza | din _arhiva_v1/nivel6 |
| Pattern Hierarhic | echipe cu faze | din _arhiva_v1/nivel6 |
| Specialist Panel | perspective multiple | din _arhiva_v1/nivel6 |
| A2A prin fisiere | comunicare inter-agent | din _arhiva_v1/nivel6 |
| Orchestrator explicit | algoritm scris pe disc | din _arhiva_v1/nivel6 |
| Review loop (Developer <-> Reviewer) | iteratii pana la APPROVE | din _arhiva_v1/nivel6 |

---

## Nivel 8 — MCP Servers

**Ce inveti:** conectarea Claude la sisteme externe.

| Feature | Descriere | Status |
|---------|-----------|--------|
| .mcp.json configurare | definire servere MCP | din _arhiva_v1/nivel7 |
| mcp-server-sqlite | baza de date SQLite | din _arhiva_v1/nivel7 |
| enableAllProjectMcpServers | aprobare automata | din _arhiva_v1/nivel7 |
| ListMcpResourcesTool | listeaza resurse MCP | nivel8/README.md |
| ReadMcpResourceTool | citeste resurse MCP | nivel8/README.md |
| Alt server MCP (filesystem) | exemplu al doilea server | nivel8/README.md |

---

## Nivel 9 — Schedule + Remote Triggers

**Ce inveti:** Claude lucreaza autonom, fara tine.

| Feature | Descriere | Status |
|---------|-----------|--------|
| CronCreate | programeaza taskuri | din _arhiva_v1/nivel7 |
| CronDelete / CronList | gestionare job-uri | din _arhiva_v1/nivel7 |
| Durable jobs | supravietuiesc restartului | din _arhiva_v1/nivel7 |
| Remote Triggers (create via CLI) | trigger apelabil extern | nivel9/README.md |
| Remote Triggers (run via API) | apelare din exterior | nivel9/README.md |

---

## Surse de continut (reconstructie completa)

```
_arhiva_v1/                          Mapat la:
├── nivel1/  ← tools de baza      → nivel1/ (+ ex5-8 noi adaugate)
├── nivel2/  ← memory             → nivel2/ (+ ex5_sessions.md)
├── nivel3/  ← hooks              → nivel4/ (hooks mutat)
├── nivel5/  ← sub-agenti        → nivel6/ (+ worktrees + tasks)
├── nivel6/  ← multi-agent       → nivel7/ (exercitii raman in nivel6/exercitii/)
└── nivel7/  ← MCP + Schedule    → nivel8/ (MCP) + nivel9/ (Schedule+Triggers)

Noi (fara corespondent in arhiva):
  nivel3/ ← Permissions + Plan Mode (creat nou)
  nivel5/ ← Skills + Agent Definitions (creat nou)
```

## Volume 2

Vezi: `_vol2/README.md`
Workspace separat: `C:/Workspace/AI_Learning_SDK/`
