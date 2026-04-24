# Nivelul 2 — Memory + Context + Sessions

Invata cum Claude isi aminteste lucruri intre conversatii, cum documentezi un proiect,
si cum gestionezi sesiunile de lucru.

## Structura
```
nivel2/
├── exercitii/
│   └── src/
│       └── ex5_sessions.md    ← Sessions resume/fork + /compact
└── README.md
```

## Concepte acoperite

| Feature | Exercitiu | Descriere |
|---------|-----------|-----------|
| Memory types | Ex 1 | user/feedback/project/reference |
| MEMORY.md index | Ex 2 | indexul memoriei |
| CLAUDE.md | Ex 3-4 | context auto-incarcat |
| Sessions resume | Ex 5 | reia o sesiune anterioara |
| Sessions fork | Ex 5 | copiaza o sesiune |
| /compact manual | Ex 5 | comprima contextul manual |

---

## Ex 1 — Salveaza o memorie

> Spune lui Claude: "Retine ca prefer raspunsuri scurte, fara rezumate la final"

**Ce inveti:** Claude scrie in `~/.claude/projects/.../memory/`, creaza/actualizeaza `MEMORY.md`.

**Tipuri de memorie:**

| Tip | Continut | Exemplu |
|-----|---------|---------|
| `user` | Cine esti, preferinte | "prefer Python peste JS" |
| `feedback` | Ce a mers/nu a mers | "nu adauga comentarii la cod" |
| `project` | Decizii, context, deadline | "folosim pytest, nu unittest" |
| `reference` | Linkuri, locatii externe | "docs la confluence.company.com" |

**Structura fisier memorie:**
```markdown
---
name: Preferinta raspunsuri
description: Stilul de raspuns preferat
type: feedback
---

Raspunsuri scurte, fara rezumate la final.
**Why:** Utilizatorul poate citi diff-ul direct.
**How to apply:** Omite paragraful "Am facut urmatoarele" de la final.
```

---

## Ex 2 — Creeaza CLAUDE.md

> Spune lui Claude: "Creeaza CLAUDE.md pentru proiectul AI_Learning"

**Ce inveti:** Structura CLAUDE.md, ce informatii sunt utile.

**Structura recomandata CLAUDE.md:**
```markdown
# Proiect: AI_Learning

## Structura
nivel1/ → tools de baza
nivel2/ → memory + sessions
...

## Comenzi utile
python reset.py <nivel>   # reseteaza exercitii
python -m pytest nivel1/exercitii/src/

## Conventii
- Fisierele de exercitii: .md pentru documentatie, .py pentru cod
- Nu modifica _original/
```

---

## Ex 3 — Testeaza memoria

> Inchide si redeschide Claude. Intreaba: "Ce stii despre mine?"

**Ce inveti:** Memoria persista intre conversatii (nu depinde de sesiune).

Observa: Claude citeste automat fisierele din `memory/` la start.

---

## Ex 4 — Actualizeaza o memorie

> Spune: "Schimba — de fapt prefer raspunsuri detaliate cu exemple de cod"

**Ce inveti:** Claude actualizeaza memoria existenta (nu creeaza duplicate).
Verifica `MEMORY.md` — trebuie sa reflecte noua preferinta.

---

## Ex 5 — Sessions: Resume, Fork, /compact

> Citeste `exercitii/src/ex5_sessions.md` pentru instructiuni complete.

**Resume:** `claude --resume` — continua de unde ai lasat
**Fork:** `claude --fork` — copiaza sesiunea pentru o ramura alternativa
**/compact:** scrie `/compact` in conversatie — comprima istoria

---

## Reset
```bash
python reset.py 2
```
