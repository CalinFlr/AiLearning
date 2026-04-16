# Ex 3 — Remote Triggers

## Ce este

Un Remote Trigger permite ca **cineva din afara sesiunii** sa porneasca un task Claude.
Use cases: CI/CD pipeline, webhook, script extern, alt sistem.

## Cum functioneaza (conceptual)

```
Script extern / CI/CD / Webhook
         |
         | POST /v1/claude_code/routines/{id}/fire
         |
         v
Claude Code ruleaza task-ul autonom
         |
         v
Rezultat salvat / notificare trimisa
```

## Creare via CLI (metoda recomandata)

Remote Triggers (numite "Routines" in API) se creeaza din Claude Code CLI cu comanda `/schedule` sau din interfata web la claude.ai/code/routines.

```bash
# In CLI Claude Code:
/schedule "Fa audit la nivel1/exercitii/src/ si salveaza raportul"
```

## Apelare programatica (dupa creare)

Odata creat un trigger, poate fi apelat din exterior:

```bash
curl -X POST https://api.anthropic.com/v1/claude_code/routines/{routine_id}/fire \
  -H "Authorization: Bearer $ANTHROPIC_TOKEN" \
  -H "anthropic-beta: experimental-cc-routine-2026-04-01" \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d '{"text": "context optional pentru acest run"}'
```

## Cu RemoteTrigger tool (in sesiune)

```python
# Listeaza triggere existente
RemoteTrigger(action="list")

# Ruleaza un trigger existent
RemoteTrigger(action="run", trigger_id="audit-nivel1")

# Verifica status
RemoteTrigger(action="get", trigger_id="audit-nivel1")
```

## Nota despre API

Crearea de triggere prin API (`RemoteTrigger(action="create", ...)`) este in beta privata.
Schema exacta a body-ului nu este documentata public (2026-04).
Metoda stabila: creeaza din CLI sau web UI, apoi apeleaza prin API.

## Diferenta fata de Schedule (CronCreate)

| CronCreate | RemoteTrigger |
|-----------|---------------|
| Pornit de timp (cron) | Pornit de eveniment extern |
| "La 9:00 in fiecare zi" | "Cand CI/CD-ul deployeaza" |
| Sesiune locala | Apelabil din orice sistem |
| Durable optional | Persistent pe claude.ai |
