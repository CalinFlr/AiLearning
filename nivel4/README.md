# Nivelul 4 — Hooks & Automation

Invata cum sa automatizezi actiuni in Claude Code folosind hooks.

## Structura
```
nivel4/
├── exercitii/
│   └── src/
│       ├── ex4_new_hook_types.md   ← Hooks noi (TaskCreated, SubagentStart etc.)
└── README.md
```

## Concepte acoperite

| Feature | Exercitiu | Descriere |
|---------|-----------|-----------|
| PostToolUse hook | Ex 1 | dupa editare fisiere |
| PreToolUse hook | Ex 2 | inainte de tool (poate bloca) |
| Stop hook | Ex 3 | cand Claude termina |
| Hook types: command | Ex 1-3 | comanda shell |
| Hook types: prompt | Ex 2 | evaluare LLM (da/nu) |
| Hook types: agent | Ex 2 | agent verifier cu tools |
| TaskCreated hook | Ex 4 | cand se creeaza un task |
| TaskCompleted hook | Ex 4 | cand se completeaza un task |
| SubagentStart hook | Ex 4 | cand porneste un sub-agent |
| SubagentStop hook | Ex 4 | cand termina un sub-agent |
| FileChanged hook | Ex 4 | cand se modifica un fisier |
| SessionStart hook | Ex 4 | la inceputul sesiunii |

---

## Ierarhia settings (recapitulare din Nivel 3)

```
~/.claude/settings.json           ← USER (global)
.claude/settings.json             ← PROJECT
.claude/settings.local.json       ← LOCAL (gitignored)
```

---

## Ex 1 — Hook simplu: Stop

> Spune lui Claude: "Seteaza un hook care afiseaza 'Gata!' cand Claude termina"

Adauga in `~/.claude/settings.json`:
```json
{
  "hooks": {
    "Stop": [{
      "hooks": [{
        "type": "command",
        "command": "echo '{\"systemMessage\": \"Gata! Claude a terminat.\"}'"
      }]
    }]
  }
}
```

**Ce inveti:** `systemMessage` afiseaza un mesaj vizibil in UI.

---

## Ex 2 — Hook PostToolUse: Test runner automat

> Spune lui Claude: "Fa un hook care ruleaza testele automat dupa fiecare editare Python"

Adauga in `.claude/settings.json`:
```json
{
  "hooks": {
    "PostToolUse": [{
      "matcher": "Edit|Write",
      "hooks": [{
        "type": "command",
        "command": "f=$(jq -r '.tool_input.file_path // .tool_response.filePath'); echo \"$f\" | grep -q '\\.py$' && cd /c/Workspace/AI_Learning && python -m pytest nivel1/exercitii/src/test_calculator.py -q 2>&1 | tail -5 || true"
      }]
    }]
  }
}
```

**Ce inveti:** `matcher` filtreaza tool-urile, `jq` extrage calea fisierului.

---

## Ex 3 — Hook PreToolUse: Guardrail cu prompt

> Spune lui Claude: "Fa un hook care intreaba un model AI daca o comanda Bash e sigura"

```json
{
  "hooks": {
    "PreToolUse": [{
      "matcher": "Bash",
      "hooks": [{
        "type": "prompt",
        "prompt": "Comanda urmatoare e sigura de rulat in context de invatare? $ARGUMENTS. Raspunde doar: SAFE sau UNSAFE"
      }]
    }]
  }
}
```

**Ce inveti:** Tipul `prompt` — un model evalueaza si poate bloca executia.

---

## Ex 4 — Hook types noi

> Citeste `exercitii/src/ex4_new_hook_types.md` pentru detalii.

### Hooks disponibile (lista completa)

| Event | Cand se declanseaza |
|-------|---------------------|
| `PreToolUse` | Inainte de orice tool |
| `PostToolUse` | Dupa tool reusit |
| `PostToolUseFailure` | Dupa tool esuat |
| `Stop` | Cand Claude termina raspunsul |
| `SessionStart` | La inceputul sesiunii |
| `PreCompact` | Inainte de compactare context |
| `PostCompact` | Dupa compactare context |
| `UserPromptSubmit` | Cand tu trimiti un mesaj |
| `Notification` | La notificari Claude |
| `PermissionRequest` | Cand Claude cere permisiune |

### Hook JSON output (ce poate returna un hook)

```json
{
  "systemMessage": "Mesaj afisat in UI",
  "continue": false,
  "stopReason": "Motivul blocarii",
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "allow",
    "additionalContext": "Context injectat in model"
  }
}
```

---

## Ex 5 — SessionStart hook

Ruleaza o data la inceputul sesiunii — util pentru setup automat.

```json
{
  "hooks": {
    "SessionStart": [{
      "hooks": [{
        "type": "command",
        "command": "echo '{\"systemMessage\": \"Sesiune pornita. Directorul de lucru: /c/Workspace/AI_Learning\"}'"
      }]
    }]
  }
}
```

> Exercitiu: Adauga un SessionStart hook care afiseaza data si ora curenta.

---

## Structura completa a unui hook

```json
{
  "hooks": {
    "EVENT_NAME": [{
      "matcher": "ToolName|AltTool",    // optional (pentru tool events)
      "hooks": [{
        "type": "command",              // sau "prompt" sau "agent"
        "command": "comanda-shell",
        "timeout": 30,                  // secunde (optional)
        "statusMessage": "Se ruleaza..."
      }]
    }]
  }
}
```

---

## Reset
```bash
python reset.py 4
```
