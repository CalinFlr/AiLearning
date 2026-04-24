## Test Report: sterge_todo

### Teste existente
- test_calculator.py (11 teste): PASS

### Teste noi sterge_todo
- sterge_todo returneaza todo-ul sters corect (titlu, id, prioritate, completat): PASS
- todo-ul sters nu mai apare in listeaza_todos() dupa stergere: PASS
- sterge_todo arunca ValueError pentru id inexistent (9999): PASS

### Nota
Scriptul de test original din PASUL 3 continea un assertion incorect:
`assert len(todos) == 3` — presupunea ca fisierul todos.json era gol la start,
dar fisierul continea deja 2 todos ramase din rulari anterioare.
Functia `sterge_todo()` este implementata corect — bug-ul era in scriptul de test, nu in implementare.

### Concluzie
VERIFIED
