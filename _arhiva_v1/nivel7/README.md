# Nivelul 7 — MCP, Schedule & Remote Triggers

Ultimul nivel din Volume 1. Conectezi Claude la sisteme externe si il faci sa lucreze autonom.

---

## Cele 3 capabilitati noi

### MCP — Model Context Protocol
Claude se conecteaza la **sisteme externe** prin servere MCP.
Exemple: baze de date SQLite, browsere, filesystem extern, APIs, GitHub, Slack.

Fara MCP: Claude poate citi/scrie fisiere locale prin tools built-in.
Cu MCP: Claude poate interoga o baza de date, controla un browser, citi emailuri.

```json
// .claude/settings.json
{
  "mcpServers": {
    "sqlite": {
      "command": "uvx",
      "args": ["mcp-server-sqlite", "--db-path", "data/todos.db"]
    }
  }
}
```

### Schedule — CronCreate
Claude programeaza taskuri sa ruleze **automat la ore fixe**, fara sa fii tu prezent.

```python
CronCreate(
    cron="0 9 * * 1-5",   # luni-vineri la 9:00
    prompt="Citeste todos.json si raporteaza ce e nefacut",
    recurring=True,
    durable=True           # supravietuieste restartului
)
```

**Limitari importante:**
- Job-urile ruleaza doar cat timp REPL-ul e activ (sesiunea e deschisa)
- `durable=True` persista in `.claude/scheduled_tasks.json` si supravietuieste restartului
- Recurring jobs expira dupa 7 zile

### Remote Triggers
Cineva din **afara sesiunii** (un script, un webhook, un alt sistem) porneste un task Claude.

```python
# Creezi trigger-ul o data
RemoteTrigger(action="create", body={
    "name": "daily-audit",
    "prompt": "Fa audit la nivel1/exercitii/src/ si salveaza raportul"
})

# Oricine poate apela trigger-ul (din alt script, CI/CD, etc.)
RemoteTrigger(action="run", trigger_id="daily-audit")
```

---

## Exercitii

### Ex 1 — MCP SQLite: todo manager pe baza de date
> Configureaza MCP server SQLite, muta todos din JSON in DB, interogeaza cu SQL

### Ex 2 — Schedule: raport automat de todos
> CronCreate care citeste todos.json la ore fixe si raporteaza ce e restant

### Ex 3 — Remote Trigger: audit la cerere
> Creaza un trigger care poate fi apelat din afara sesiunii pentru a rula auditul

---

## Diferenta fata de nivelurile anterioare

| Nivel 1-4 | Nivel 5-6 | Nivel 7 |
|-----------|-----------|---------|
| Tu ceri, Claude face | Claude coordoneaza agenti | Claude lucreaza fara tine |
| Sync, interactiv | Async cu notificari | Autonom, programat |
| Tools locale | Tools + sub-agenti | Tools + sisteme externe |

---

## Reset
```bash
python reset.py 7
```
