# Ex 2 — Schedule: Raport automat de todos

## Ce am creat

```python
CronCreate(
    cron="*/2 * * * *",     # la fiecare 2 minute (pentru demo)
    prompt="""Citeste C:/Workspace/AI_Learning/nivel7/exercitii/data/todos.db
folosind Python sqlite3. Raporteaza: cate todos sunt necompletate
si care e cel mai urgent (prioritate inalta).
Format: 'RAPORT TODOS: X necompletate, urgent: [titlu]'""",
    recurring=True,
    durable=False            # session-only, dispare la restart
)
# Job ID returnat: 5bcb8d50
```

## Parametrii CronCreate

| Parametru | Valoare | Explicatie |
|-----------|---------|-----------|
| `cron` | `"*/2 * * * *"` | Expresie cron standard 5 campuri (local time) |
| `recurring` | `True` | Repeta la fiecare match (vs one-shot) |
| `durable` | `False` | Session-only — moare cand Claude iese |
| `durable` | `True` | Persista in `.claude/scheduled_tasks.json` |

## Expresii cron utile

```
*/2 * * * *      = la fiecare 2 minute
0 9 * * 1-5      = luni-vineri la 9:00
0 */4 * * *      = la fiecare 4 ore
0 8 * * *        = in fiecare zi la 8:00
30 14 * * 5      = vineri la 14:30
```

**Regula:** evita :00 si :30 exacte — alege minute offset (7, 13, 47 etc.)
pentru a nu supraincarca serverele impreuna cu milioane de alti utilizatori.

## Gestionare job-uri

```python
# Listeaza toate job-urile active
CronList()

# Sterge un job
CronDelete(id="5bcb8d50")
```

## Limitari importante

- Job-urile ruleaza **doar cat timp REPL-ul e activ** (sesiunea e deschisa)
- `durable=True` supravietuieste restartului — scris in `.claude/scheduled_tasks.json`
- Recurring jobs **expira automat dupa 7 zile**
- Jitter mic adaugat automat: recurring ~10% din perioada (max 15 min)

## Use cases reale

```python
# Verificare zilnica todos restante
CronCreate(cron="3 9 * * *", prompt="Citeste todos.db si raporteaza ce e restant", durable=True)

# Monitor fisier de log la fiecare 5 minute
CronCreate(cron="*/5 * * * *", prompt="Citeste ultimele 20 linii din app.log si alerteaza daca exista ERROR")

# Raport saptamanal vineri
CronCreate(cron="0 17 * * 5", prompt="Genereaza raport saptamanal din git log --since='1 week ago'", durable=True)
```
