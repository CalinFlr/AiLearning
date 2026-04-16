# Ex 1 — MCP SQLite (referinta)

Exercitiul complet este documentat in:
`nivel7/exercitii/src/ex1_mcp.md`

## Rezumat rapid

### Configuratie activa in proiect

**.mcp.json** (la radacina):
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

**Dupa restart:** MCP-ul e activ. Testeaza:
```
Arata-mi toate todos-urile din baza de date, ordonate dupa prioritate
```

## Ex 2 — ListMcpResourcesTool

Daca serverul MCP expune resurse (nu doar tools):
```
Listeaza resursele disponibile pe serverul MCP todos-sqlite
```

## Ex 3 — Al doilea server MCP (filesystem)

> Spune lui Claude: "Adauga serverul MCP filesystem in .mcp.json,
> cu acces la C:/Workspace"

```json
{
  "mcpServers": {
    "todos-sqlite": { ... },
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "C:/Workspace"]
    }
  }
}
```

Dupa restart, testeaza:
```
Foloseste serverul MCP filesystem sa listeze fisierele .py din AI_Learning
```

Vezi `nivel8/README.md` pentru documentatie completa.
