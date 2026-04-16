# Ex 3 — Plan Mode: Claude propune, tu aprobi

## Ce este Plan Mode

In Plan Mode, Claude NU actioneaza direct. In schimb:
1. Analizeaza cererea
2. Propune un plan detaliat (ce va face, in ce ordine)
3. Asteapta aprobarea ta
4. Executa abia dupa OK

## Cum activezi Plan Mode

**Varianta 1 — Manual, o singura cerere:**
Scrie `/plan` la inceputul mesajului:
```
/plan Refactorizeaza todo_manager.py sa foloseasca o clasa TodoStorage
```

**Varianta 2 — Implicit, toate cererile:**
In `.claude/settings.local.json`:
```json
{
  "permissions": {
    "defaultMode": "plan"
  }
}
```

## Exercitiu A — Plan explicit

> Spune lui Claude:
```
/plan Imbunatateste calculator.py:
- adauga type hints la toate functiile
- adauga validare: ValueError pentru input non-numeric
- adauga docstring la fiecare functie
```

**Ce se intampla:**
- Claude afiseaza planul (ce fisiere modifica, ce schimbari face)
- Tu poti modifica planul inainte de executie
- Dupa OK: Claude executa

**Ce poti face cu planul propus:**
- Aprobi → `proceed` sau `ok` sau `da`
- Modifici → `fa asta dar nu aia`
- Refuzi → `nu, fa altfel: ...`

## Exercitiu B — Plan Mode implicit

> Spune lui Claude: "Activeaza Plan Mode implicit in settings local"

Dupa activare, testeaza cu o cerere simpla:
```
Adauga o functie factorial(n) in calculator.py
```

Observa: Claude propune un plan chiar si pentru lucruri simple.

## Exercitiu C — Modifica planul inainte de executie

> Cere un plan complex, apoi modifica-l:
```
/plan Adauga sistem de logging in todo_manager.py:
- log la fiecare adaugare
- log la fiecare stergere
- log la fiecare marcare ca completat
```

Cand Claude propune planul, raspunde:
```
Fa logging doar pentru adaugare si stergere, nu si pentru marcare.
Foloseste logging standard Python, nu print.
```

## Cand sa folosesti Plan Mode

| Situatie | Recomandat? |
|---------|------------|
| Refactorizare mare (5+ fisiere) | Da |
| Adaugare feature simpla | Optinal |
| Stergere cod | Da (ireversibil) |
| Rulare teste | Nu (risc mic) |
| Explorare codebase | Nu (read-only) |

## Plan Mode vs Auto Mode

| Plan Mode | Auto Mode |
|-----------|-----------|
| Claude propune, tu aprobi | Claude face direct |
| Mai lent, mai controlat | Mai rapid, mai riscant |
| Bun pentru changes mari | Bun pentru sesiuni de debug |
| Poti modifica planul | Nu poti interveni |
