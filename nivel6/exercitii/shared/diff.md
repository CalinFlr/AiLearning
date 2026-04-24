## Implementare: sterge_todo

### Cod adaugat
```python
def sterge_todo(todo_id):
    todos = incarca_todos()
    for todo in todos:
        if todo["id"] == todo_id:
            todos.remove(todo)
            salveaza_todos(todos)
            return todo
    raise ValueError(f"TODO cu id {todo_id} nu exista!")
```

### Decizii
- **Iterare cu `for` + `list.remove(todo)`**: Consistent cu stilul existent din `marcheaza_completat()` — foloseste acelasi pattern de iterare. `remove()` elimina prima aparitie a obiectului gasit, ceea ce este corect deoarece `todo` este referinta directa la elementul gasit.
- **Salvare inainte de `return`**: `salveaza_todos(todos)` este apelat inainte de `return todo` pentru a garanta persistenta modificarii pe disk. Ordinea conteaza — daca salvarea esueaza, exceptia se propaga si nu returnam un rezultat fals pozitiv.
- **Returnam todo-ul sters**: Returnam obiectul eliminat (nu `True` sau `None`) pentru a permite apelantului sa inspecteze ce a fost sters — design util si consistent cu `marcheaza_completat()` care returneaza tot todo-ul modificat.
- **`raise ValueError` cu mesaj descriptiv**: Urmeaza exact acelasi pattern din `marcheaza_completat()`, mesajul include `todo_id` pentru debuggability.
- **Pozitie in fisier**: Functia este inserata imediat dupa `marcheaza_completat()` si inainte de `listeaza_todos()`, conform cerintei din design (`"pozitie_in_fisier": "dupa marcheaza_completat"`).

### Edge cases tratate
- **`todo_id` nu exista in lista**: Bucla `for` parcurge intreaga lista fara a gasi o potrivire, iar dupa iesirea din bucla se executa `raise ValueError(f"TODO cu id {todo_id} nu exista!")`.
- **Lista de todos este goala**: `incarca_todos()` returneaza `[]`, bucla `for` nu executa nicio iteratie, se ajunge direct la `raise ValueError`.
- **`todo_id` este de tip gresit (ex: string in loc de int)**: Comparatia `todo["id"] == todo_id` returneaza `False` pentru toate elementele (Python nu ridica exceptie la comparatie intre tipuri diferite), iar la final se arunca `ValueError`. Eroarea nu este mascata.
- **Fisierul JSON nu exista inca**: `incarca_todos()` detecteaza absenta fisierului si returneaza `[]`, comportamentul este identic cu cazul listei goale — se arunca `ValueError`.
- **Fisierul JSON este corupt**: `incarca_todos()` va arunca `json.JSONDecodeError` la `json.load()`. Aceasta exceptie se propaga nefiltrat din `sterge_todo()`, ceea ce este comportamentul corect — nu ascundem erori de coruptie a datelor.

### Modificari fata de review anterior (daca aplicabil)
- Nu exista review anterior. Aceasta este prima iteratie de implementare.
