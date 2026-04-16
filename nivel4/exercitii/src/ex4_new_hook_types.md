# Ex 4 — Hook types noi in Claude Code

## Hook-urile adaugate recent

Dincolo de clasicele PostToolUse/PreToolUse/Stop, Claude Code are
hook-uri pentru evenimentele legate de tasks si sub-agenti.

## TaskCreated si TaskCompleted

Ruleaza cand Claude creeaza sau completeaza un task (TaskCreate/TaskUpdate tools).

```json
{
  "hooks": {
    "PostToolUse": [{
      "matcher": "TaskCreate",
      "hooks": [{
        "type": "command",
        "command": "task=$(jq -r '.tool_input.title'); echo \"$(date): Task creat: $task\" >> /tmp/task-log.txt"
      }]
    }]
  }
}
```

### Exercitiu

1. Adauga hook-ul de mai sus in settings.json
2. Cere lui Claude: "Sparge implementarea sterge_todo in 3 task-uri"
3. Verifica `/tmp/task-log.txt` — fiecare task creat trebuie sa apara

---

## SubagentStart si SubagentStop

Ruleaza cand un sub-agent (Agent tool) porneste sau se termina.
Util pentru: logging, timing, limitare resurse.

```json
{
  "hooks": {
    "PreToolUse": [{
      "matcher": "Agent",
      "hooks": [{
        "type": "command",
        "command": "echo \"$(date): Sub-agent pornit\" >> /tmp/agent-log.txt"
      }]
    }],
    "PostToolUse": [{
      "matcher": "Agent",
      "hooks": [{
        "type": "command",
        "command": "echo \"$(date): Sub-agent terminat\" >> /tmp/agent-log.txt"
      }]
    }]
  }
}
```

### Exercitiu

1. Adauga hook-urile de mai sus
2. Cere lui Claude: "Analizeaza nivel1/ cu un agent explorator"
3. Verifica `/tmp/agent-log.txt`

---

## PreCompact si PostCompact

```json
{
  "hooks": {
    "PreCompact": [{
      "matcher": "manual",
      "hooks": [{
        "type": "command",
        "command": "echo '{\"systemMessage\": \"Context pe cale sa fie compactat. Salveaza ce e important!\"}'"
      }]
    }],
    "PostCompact": [{
      "hooks": [{
        "type": "command",
        "command": "summary=$(jq -r '.tool_input.summary // \"\"'); echo \"$(date): Compact facut\" >> /tmp/compact-log.txt"
      }]
    }]
  }
}
```

**matcher pentru PreCompact:**
- `"manual"` — declansata de `/compact`
- `"auto"` — declansata automat la limita contextului

### Exercitiu

1. Adauga PreCompact hook cu `"manual"` matcher
2. Scrie `/compact` in conversatie
3. Observa mesajul de avertizare inainte de compactare

---

## UserPromptSubmit

Ruleaza cand TU trimiti un mesaj. Poate bloca sau modifica.

```json
{
  "hooks": {
    "UserPromptSubmit": [{
      "hooks": [{
        "type": "command",
        "command": "msg=$(jq -r '.tool_input.message // \"\"'); echo \"$(date): User: $msg\" | head -c 200 >> /tmp/prompt-log.txt; echo '' >> /tmp/prompt-log.txt"
      }]
    }]
  }
}
```

**Atentie:** UserPromptSubmit poate vedea tot ce scrii — nu loga parole/tokeni!

---

## PermissionRequest

Ruleaza cand Claude cere permisiunea pentru o actiune.
Poate decide automat `allow`/`deny`/`ask`.

```json
{
  "hooks": {
    "PermissionRequest": [{
      "matcher": "Bash",
      "hooks": [{
        "type": "prompt",
        "prompt": "Aceasta comanda Bash e sigura pentru un proiect educational? $ARGUMENTS"
      }]
    }]
  }
}
```

Output-ul hook-ului:
```json
{
  "hookSpecificOutput": {
    "hookEventName": "PermissionRequest",
    "permissionDecision": "allow",
    "permissionDecisionReason": "Comanda e read-only"
  }
}
```

---

## Rezumat: care hook pentru ce scenariu

| Scenariu | Hook recomandat |
|---------|----------------|
| Formateaza cod dupa editare | `PostToolUse` + `Edit\|Write` |
| Ruleaza teste automat | `PostToolUse` + `Edit\|Write` |
| Bloca comenzi periculoase | `PreToolUse` + `Bash` |
| Log de activitate | `PostToolUse` fara matcher |
| Mesaj la final sesiune | `Stop` |
| Setup la start sesiune | `SessionStart` |
| Avertizare inainte de compact | `PreCompact` + `"manual"` |
| Auto-aproba comenzi safe | `PermissionRequest` + prompt |
| Track sub-agenti | `PreToolUse`/`PostToolUse` + `Agent` |
