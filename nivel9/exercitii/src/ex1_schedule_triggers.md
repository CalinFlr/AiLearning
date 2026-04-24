# Ex 1 — Schedule & Remote Triggers (referinta)

Exercitiile complete sunt documentate in:
- `nivel7/exercitii/src/ex2_schedule.md` — CronCreate, durable jobs
- `nivel7/exercitii/src/ex3_remote_trigger.md` — Remote Triggers

## Rezumat rapid

### CronCreate
```python
CronCreate(
    cron="*/2 * * * *",
    prompt="Citeste todos.db si raporteaza necompletate",
    recurring=True,
    durable=False
)
```

```python
CronList()                  # listeaza job-uri active
CronDelete(id="job_id")     # sterge job
```

### Remote Triggers
Creaza din CLI: `/schedule "descrie task-ul"`
Apeleaza din exterior cu curl — vezi `ex3_remote_trigger.md`.

## Exercitiu practic

> Spune lui Claude:
```
Creeaza un job care la fiecare 2 minute citeste todos.db
si raporteaza cate todos sunt necompletate.
Foloseste durable=False (session-only).
```

Dupa 2 minute, verifica ca a rulat. Apoi sterge-l cu CronDelete.

Vezi `nivel9/README.md` pentru documentatie completa.
