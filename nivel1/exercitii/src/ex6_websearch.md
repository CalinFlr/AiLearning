# Ex 6 — WebSearch: Cautare web inteligenta

## Ce inveti

`WebSearch` cauta pe web si returneaza rezultate relevante.
Diferenta fata de WebFetch: nu stii URL-ul in avans — pui o intrebare.

## Exercitiu

Spune lui Claude:

```
Cauta pe web "Python best practices error handling 2024"
si aplica una din recomandari in todo_manager.py.
```

**Ce se intampla intern:**
1. Claude face `WebSearch(query="Python best practices error handling 2024")`
2. Primeste lista de rezultate (titlu + snippet + URL)
3. Optic, face `WebFetch` pe rezultatul cel mai relevant
4. Extrage informatia si o aplica in cod

## Variante de exercitiu

### Varianta A — Research pentru o decizie tehnica
```
Cauta "python unittest vs pytest 2024 comparison"
si recomanda-mi pe care sa-l folosesc pentru test_calculator.py.
```

### Varianta B — Bug hunt
```
Cauta "python json.dumps TypeError not serializable fix"
si explica-mi cauza si solutia.
```

### Varianta C — Librarie noua
```
Cauta "python rich library terminal output"
si arata-mi cum as putea folosi Rich pentru a afisa todo-urile
intr-un tabel frumos in terminal.
```

## Cum functioneaza WebSearch

```python
WebSearch(query="Python pathlib tutorial")
# Returneaza: lista de rezultate cu titlu, URL, snippet
```

WebSearch ≠ browser. Nu vede imaginile, nu executa JavaScript,
returneaza doar metadata rezultatelor (titlu + snippet).

Pentru continut complet: WebFetch pe URL-ul gasit.

## Pattern combinat WebSearch + WebFetch

Claude face adesea asta automat:
1. `WebSearch("cum sa fac X")` → gaseste cel mai bun URL
2. `WebFetch(url=<url gasit>)` → citeste pagina completa
3. Aplica informatia in cod

## Diferenta fata de WebFetch

| WebFetch | WebSearch |
|---------|-----------|
| Stii URL-ul | Nu stii URL-ul |
| Citeste o pagina | Cauta pe web |
| Returneaza continut complet | Returneaza lista de rezultate |
| Mai rapid | Mai lent (query → resultate) |

## Cand e util

- Cand nu stii exact unde e documentatia
- Research pentru o decizie tehnica
- Verificat daca exista o librarie pentru ceva
- Comparatii intre optiuni (librarie A vs B)
