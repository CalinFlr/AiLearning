# Ex 7 — Monitor: Urmareste procese background

## Ce inveti

`Monitor` urmareste output-ul unui proces background lansat cu `Bash(run_in_background=True)`.
Fara Monitor, Claude porneste procesul si nu mai stie ce se intampla.

## Exercitiu

Spune lui Claude:

```
Porneste scripts/background_task.py in background si urmareste-i progresul.
Anunta-ma cand termina si spune-mi cate todos a procesat.
```

**Ce se intampla intern:**
```python
# Pasul 1: Claude lanseaza procesul in background
Bash(
    command="python scripts/background_task.py",
    run_in_background=True
)
# Returneaza: process_id (ex: "proc_abc123")

# Pasul 2: Claude urmareste output-ul
Monitor(process_id="proc_abc123")
# Primeste notificari pentru fiecare linie stdout
# Blocheaza pana procesul termina sau pana la timeout
```

## Ce este Monitor (tehnic)

```python
Monitor(
    process_id="proc_abc123",   # ID din Bash(run_in_background=True)
    timeout=60                   # secunde max de asteptat (optional)
)
```

- Primeste **fiecare linie de stdout** ca notificare separata
- Se termina cand procesul termina SAU la timeout
- Claude poate procesa notificarile si raporta progresul

## Pattern complet: Bash + Monitor

```
Bash(run_in_background=True) → process_id
         ↓
Monitor(process_id) ← primeste notificari line-by-line
         ↓
Claude proceseaza si raporteaza
```

## Variante de exercitiu

### Varianta A — Monitor cu timeout
```
Porneste background_task.py cu un timeout de 10 secunde.
Daca nu termina in timp, raporteaza ce s-a procesat pana atunci.
```

### Varianta B — Monitor + log
```
Porneste background_task.py in background.
In paralel, citeste data/progress.log la fiecare 5 secunde
si arata-mi ultima linie din log.
```

### Varianta C — Multiple procese in paralel
```
Porneste background_task.py de doua ori in paralel
si monitorizeaza ambele. Raporteaza care termina primul.
```

## Diferenta fata de Bash normal

| `Bash(command)` | `Bash(command, run_in_background=True)` |
|-----------------|----------------------------------------|
| Blocheaza pana termina | Returneaza imediat process_id |
| Output la final | Output line-by-line prin Monitor |
| Claude asteapta | Claude poate face altceva |
| Max ~2 min | Poate dura ore |

## Cand e util

- Procese lungi (build, test suite, training ML)
- Monitorizat un server sau daemon
- Rulat mai multe task-uri in paralel
- Verificat daca un script a esuat sau reusit
