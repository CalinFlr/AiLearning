# Ex 5 — WebFetch: Documentatie on-demand

## Ce inveti

Claude poate citi pagini web direct — fara sa copii-pastezi tu documentatia.
`WebFetch` face fetch la un URL si returneaza continutul (HTML convertit la text).

## Exercitiu

Spune lui Claude:

```
Citeste documentatia Python pentru modulul pathlib
(https://docs.python.org/3/library/pathlib.html)
si explica-mi diferenta dintre Path.resolve() si Path.absolute().
Apoi verifica daca config.py din proiect foloseste corect pathlib.
```

**Ce se intampla intern:**
1. Claude face `WebFetch(url="https://docs.python.org/3/library/pathlib.html")`
2. Citeste continutul paginii (convertit din HTML la markdown)
3. Extrage informatia relevanta
4. Compara cu codul din `config.py`

## Variante de exercitiu

### Varianta A — Documentatie pentru o librarie
```
Fa fetch la https://docs.python.org/3/library/json.html
si spune-mi ce parametri accepta json.dumps() pentru formatare frumoasa.
```

### Varianta B — Best practices
```
Citeste https://peps.python.org/pep-0008/ (PEP 8 — Style Guide)
si verifica daca calculator.py respecta conventiile de naming.
```

### Varianta C — README extern
```
Citeste README-ul unui proiect open source (ex: https://raw.githubusercontent.com/psf/requests/main/README.md)
si rezuma in 3 bullets ce face libraria requests.
```

## Ce returneaza WebFetch

```python
WebFetch(
    url="https://docs.python.org/3/library/pathlib.html",
    prompt="Extrage doar sectiunea despre resolve() si absolute()"
    # prompt optional — daca e dat, Claude filtreaza continutul
)
```

Returneaza: text markdown extras din pagina.

## Limitari

- Nu poate face login / nu are cookies / sesiuni
- Nu executa JavaScript (fetches HTML static)
- Paginile dinamice (SPA) pot returna continut gol
- Timeout dupa ~30 secunde

## Cand e util

- Citit documentatia fara sa parasesti editorul
- Verificat daca o API externa s-a schimbat
- Extras date dintr-o pagina web simpla
- Citit fisiere raw de pe GitHub
