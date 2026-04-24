# Ex 8 — AskUserQuestion: Clarificari interactive cu optiuni

## Ce inveti

`AskUserQuestion` permite lui Claude sa puna o intrebare cu optiuni predefinite
inainte sa actioneze. Folosit cand o decizie depinde de preferinta ta.

## Exercitiu

Spune lui Claude:

```
Vreau sa adaug teste pentru todo_manager.py.
Inainte sa incepi, intreaba-ma ce framework prefer si cat de detaliate sa fie testele.
```

**Ce se intampla intern:**
```python
AskUserQuestion(
    question="Ce framework de testare preferi pentru todo_manager.py?",
    options=[
        "unittest (built-in Python, fara dependente)",
        "pytest (mai simplu de scris, necesita pip install)",
        "Ambele (genereaza in ambele formate)"
    ]
)
# Asteapta raspunsul tau, apoi continua
```

## Exercitiu mai complex

```
Analizeaza calculator.py si intreaba-ma:
1. Daca sa adaug type hints
2. Daca sa adaug docstrings
3. Daca sa refactorizez pentru a folosi o clasa Calculator

Pune fiecare intrebare separat si asteapta raspunsul meu inainte sa continui.
```

## Cum functioneaza AskUserQuestion

```python
AskUserQuestion(
    question="Intrebarea ta clara",
    options=["Optiune A", "Optiune B", "Optiune C"]  # lista de optiuni
    # options e optional — fara el, raspuns text liber
)
```

- Claude **se opreste** si asteapta raspunsul tau
- Dupa ce raspunzi, Claude **continua** cu actiunea adecvata
- Cu `options`: afiseaza butoane/lista de selectat
- Fara `options`: input text liber

## Pattern: Ask → Decide → Act

```
AskUserQuestion("Preferi A sau B?", options=["A", "B"])
         ↓ (tu alegi)
Claude primeste raspunsul
         ↓
Claude face actiunea corespunzatoare
```

## Variante de exercitiu

### Varianta A — Clarificare de scope
```
Vreau sa imbunatatesc todo_manager.py.
Intreaba-ma ce aspecte sa imbunatatesti:
validare input, performanta, sau UX (mesaje mai clare).
```

### Varianta B — Decizie de arhitectura
```
Inainte sa adaugi sterge_todo in todo_manager.py,
intreaba-ma daca sa stergi dupa ID, dupa titlu, sau ambele.
```

### Varianta C — Confirmare inainte de actiune destructiva
```
Sterge toate testele din test_calculator.py si rescrie-le de la zero.
Dar inainte, cere-mi confirmarea (da/nu).
```

## Cand sa folosesti AskUserQuestion

**Foloseste cand:**
- Exista mai multe optiuni valide si nu e clar care e preferata
- Actiunea e destructiva sau greu de reversat
- Decizia depinde de context pe care tu il stii mai bine

**Nu folosi cand:**
- Exista un singur raspuns corect (nu intreba inutil)
- Informatia se poate deduce din context
- Ai deja suficiente informatii ca sa actionezi

## Comparatie cu prompturi normale

| Fara AskUserQuestion | Cu AskUserQuestion |
|---------------------|-------------------|
| Claude ghiceste ce vrei | Claude intreaba ce vrei |
| Posibil de refacut | Corecte din prima |
| Mai rapid | Mai precis |
| Bun cand e clar | Bun cand e ambiguu |
