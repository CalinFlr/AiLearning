# Nivelul 8 — MCP Servers

Invata sa conectezi Claude la sisteme externe prin Model Context Protocol.

## Structura
```
nivel8/
├── exercitii/
│   └── src/
│       └── ex1_mcp.md     ← referinta la nivel7/exercitii/src/ex1_mcp.md
└── README.md

# Configuratia MCP:
.mcp.json                   ← la radacina proiectului (NU in settings.json!)
.claude/settings.json       ← enableAllProjectMcpServers: true
nivel7/exercitii/data/todos.db ← baza de date SQLite
```

## Concepte acoperite

| Feature | Descriere |
|---------|-----------|
| .mcp.json configurare | definire servere MCP |
| mcp-server-sqlite | baza de date SQLite prin MCP |
| enableAllProjectMcpServers | aprobare automata |
| ListMcpResourcesTool | listeaza resurse MCP |
| ReadMcpResourceTool | citeste resurse MCP |

---

## Ce este MCP

MCP = Model Context Protocol. Standard pentru conectarea Claude la sisteme externe.

```
Claude ←──── MCP Server ────→ Sistem extern
            (bridge)          (SQLite, filesystem, browser, API)
```

MCP server-ul expune:
- **Tools**: functii pe care Claude le poate apela (`query`, `execute`)
- **Resources**: date pe care Claude le poate citi

---

## Configurare .mcp.json

**IMPORTANT:** MCP servers se configureaza in `.mcp.json` la radacina proiectului.
NU in `settings.json` — acolo da eroare "Unrecognized field: mcpServers".

```json
{
  "mcpServers": {
    "todos-sqlite": {
      "command": "C:/Users/CalinFlorea/AppData/Roaming/Python/Python314/Scripts/mcp-server-sqlite.exe",
      "args": ["--db-path", "C:/Workspace/AI_Learning/nivel7/exercitii/data/todos.db"]
    }
  }
}
```

`enableAllProjectMcpServers: true` in `.claude/settings.json`:
```json
{
  "enableAllProjectMcpServers": true
}
```

**Dupa configurare: restart Claude Code** — MCP se incarca la start sesiune.

---

## Ex 1 — MCP SQLite: Todo manager pe baza de date

> Exercitiu complet in `nivel7/exercitii/src/ex1_mcp.md`

### Ce ai configurat

Baza de date: `nivel7/exercitii/data/todos.db`
Schema:
```sql
CREATE TABLE todos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titlu TEXT NOT NULL,
    prioritate TEXT DEFAULT 'medie',
    completat INTEGER DEFAULT 0,
    data_creare TEXT DEFAULT (datetime('now'))
)
```

### Cum folosesti dupa restart

```
# Interogare:
"Arata-mi toate todos-urile necompletate, ordonate dupa prioritate"

# Claude apeleaza intern:
mcp__todos-sqlite__query("SELECT * FROM todos WHERE completat=0 ORDER BY prioritate")

# Adaugare:
"Adauga un todo: Invata Agent SDK, prioritate inalta"

# Claude apeleaza:
mcp__todos-sqlite__execute("INSERT INTO todos (titlu, prioritate) VALUES ('Invata Agent SDK', 'inalta')")
```

---

## Ex 2 — ListMcpResourcesTool si ReadMcpResourceTool

Daca un server MCP expune **resources** (nu doar tools):

```python
# Listeaza ce resurse sunt disponibile
ListMcpResourcesTool(server="todos-sqlite")

# Citeste o resursa specifica
ReadMcpResourceTool(server="todos-sqlite", uri="todos://all")
```

**Nota:** `mcp-server-sqlite` expune tools (query/execute), nu resources.
Resources sunt expuse de servere MCP custom sau de servere ca `filesystem`.

---

## Ex 3 — Al doilea server MCP

Poti adauga mai multe servere in `.mcp.json`:

```json
{
  "mcpServers": {
    "todos-sqlite": {
      "command": "mcp-server-sqlite.exe",
      "args": ["--db-path", "nivel7/exercitii/data/todos.db"]
    },
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "C:/Workspace"]
    }
  }
}
```

> Exercitiu: "Adauga serverul MCP filesystem si foloseste-l sa listezi
> toate fisierele .py din proiect prin MCP (nu prin Glob/Grep)"

---

## Diferenta MCP vs Tools built-in

| MCP Tool | Tool built-in (Read/Write/Bash) |
|----------|--------------------------------|
| Connecteaza la sisteme externe | Opereaza local pe fisiere |
| SQL queries la DB | Fisiere JSON / Python |
| Browser automation | Nu are browser |
| API calls | Bash + curl |
| Nevoie de server MCP | Disponibil mereu |

---

## Reset
```bash
python reset.py 8
```
