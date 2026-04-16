# Ex 1 — MCP SQLite: Todo manager pe baza de date

## Ce am configurat

### .mcp.json (la radacina proiectului)
```json
{
  "mcpServers": {
    "todos-sqlite": {
      "command": "mcp-server-sqlite.exe",
      "args": ["--db-path", "nivel7/exercitii/data/todos.db"]
    }
  }
}
```

### .claude/settings.json
```json
{
  "enableAllProjectMcpServers": true
}
```

## Baza de date creata
```
nivel7/exercitii/data/todos.db

Schema:
  todos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titlu TEXT NOT NULL,
    prioritate TEXT DEFAULT 'medie',
    completat INTEGER DEFAULT 0,
    data_creare TEXT DEFAULT (datetime('now'))
  )
```

## Cum folosesti MCP dupa restart

Dupa ce repornesti Claude Code, serverul MCP `todos-sqlite` va fi disponibil.
Claude poate folosi tool-uri MCP direct:

```
# Interogare SQL prin MCP:
"Arata-mi toate todos-urile necompletate, ordonate dupa prioritate"

# Claude va apela intern:
mcp__todos-sqlite__query("SELECT * FROM todos WHERE completat=0 ORDER BY prioritate")

# Adaugare prin MCP:
"Adauga un todo: Invata Agent SDK, prioritate inalta"

# Claude va apela:
mcp__todos-sqlite__execute("INSERT INTO todos (titlu, prioritate) VALUES ('Invata Agent SDK', 'inalta')")
```

## Diferenta fata de json + Python

| | JSON + Python (nivel1) | SQLite + MCP (nivel7) |
|--|------------------------|----------------------|
| Stocare | Fisier text | Baza de date reala |
| Interogare | Python loops | SQL queries |
| Concurenta | Race conditions | ACID transactions |
| Cautare | O(n) scan | Indexed queries |
| Claude acceseaza | Read/Write tools | MCP tools dedicate |

## Nota importanta
MCP serverul se incarca la pornirea sesiunii Claude Code.
Dupa configurarea .mcp.json, trebuie restart pentru activare.
