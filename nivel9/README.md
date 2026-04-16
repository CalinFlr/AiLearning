# Nivelul 9 — Schedule + Remote Triggers

Invata sa faci Claude sa lucreze autonom, fara tine.

## Structura
```
nivel9/
├── exercitii/
│   └── src/
│       └── referinte → nivel7/exercitii/src/ex2_schedule.md
│                     → nivel7/exercitii/src/ex3_remote_trigger.md
└── README.md
```

## Concepte acoperite

| Feature | Descriere |
|---------|-----------|
| CronCreate | programeaza task-uri periodice |
| CronDelete / CronList | gestionare job-uri |
| Durable jobs | supravietuiesc restartului |
| Remote Triggers (creare via CLI) | trigger apelabil extern |
| Remote Triggers (run via API) | apelare din exterior |

---

## CronCreate — Taskuri periodice

### Sintaxa

```python
CronCreate(
    cron="*/2 * * * *",       # expresie cron standard 5 campuri
    prompt="Citeste todos.db si raporteaza ...",
    recurring=True,            # True = repeta, False = one-shot
    durable=False              # False = session-only, True = persista
)
# Returneaza: job_id (ex: "5bcb8d50")
```

### Expresii cron utile

```
*/2 * * * *      = la fiecare 2 minute (demo)
3 9 * * *        = in fiecare zi la 9:03
0 */4 * * *      = la fiecare 4 ore
3 9 * * 1-5      = luni-vineri la 9:03
47 14 * * 5      = vineri la 14:47
```

**Regula:** evita :00 si :30 exacte — alege minute offset (3, 13, 47 etc.)

### Exercitiu A — Raport periodic todos

> Exercitiu complet in `nivel7/exercitii/src/ex2_schedule.md`

```
CronCreate(
    cron="*/2 * * * *",
    prompt="Citeste todos.db si raporteaza: cate necompletate, care e urgent",
    recurring=True,
    durable=False
)
```

### Gestionare job-uri

```python
CronList()                     # listeaza job-uri active
CronDelete(id="5bcb8d50")      # sterge un job
```

---

## Durable vs Non-durable jobs

| `durable=False` | `durable=True` |
|----------------|----------------|
| Moare cand inchizi Claude | Persista dupa restart |
| Session-only | Scris in `.claude/scheduled_tasks.json` |
| Bun pentru demo | Bun pentru productie |
| Auto-sters la inchidere | Expira dupa 7 zile |

---

## Remote Triggers

Un Remote Trigger permite ca **un sistem extern** sa porneasca un task Claude.

```
CI/CD Pipeline
    |
    | POST /v1/claude_code/routines/{id}/fire
    v
Claude Code executa task-ul autonom
    |
    v
Rezultat salvat / raportat
```

### Creare (metoda stabila — via CLI)

```bash
# In conversatia Claude Code:
/schedule "Fa audit la nivel1/exercitii/src/ si salveaza raportul"
```

Sau din interfata web: claude.ai/code/routines

### Apelare din exterior (dupa creare)

```bash
curl -X POST https://api.anthropic.com/v1/claude_code/routines/{routine_id}/fire \
  -H "Authorization: Bearer $ANTHROPIC_TOKEN" \
  -H "anthropic-beta: experimental-cc-routine-2026-04-01" \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d '{"text": "context optional pentru acest run"}'
```

**Nota:** API-ul de creare (`RemoteTrigger action="create"`) e in beta privata.
Schema body-ului nu e documentata public (stare: 2026-04).
Metoda stabila: creeaza din CLI sau web UI.

---

## Diferenta CronCreate vs Remote Triggers

| CronCreate | Remote Trigger |
|-----------|---------------|
| Pornit de timp (cron) | Pornit de eveniment extern |
| "La 9:00 in fiecare zi" | "Cand CI/CD-ul deployeaza" |
| Sesiune locala | Apelabil din orice sistem |
| Durable optional | Persistent pe claude.ai |

---

## Use cases reale

```python
# Verificare zilnica todos restante
CronCreate(cron="3 9 * * *", prompt="Citeste todos.db si raporteaza ce e restant", durable=True)

# Monitor fisier de log la fiecare 5 minute
CronCreate(cron="*/5 * * * *", prompt="Citeste ultimele 20 linii din app.log si alerteaza daca exista ERROR")

# Raport saptamanal vineri
CronCreate(cron="0 17 * * 5", prompt="Genereaza raport saptamanal din git log --since='1 week ago'", durable=True)

# Remote trigger: apelat de CI/CD dupa deploy
/schedule "Verifica ca aplicatia ruleaza corect dupa deploy si trimite raport"
```

---

## Exercitii

> Exercitiu complet Schedule: `nivel7/exercitii/src/ex2_schedule.md`
> Exercitiu complet Remote Triggers: `nivel7/exercitii/src/ex3_remote_trigger.md`

---

## Reset
```bash
python reset.py 9
```
