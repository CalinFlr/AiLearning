# Nivelul 2 — Memory System + CLAUDE.md

Invata cum Claude isi aminteste lucruri intre conversatii si cum documentezi un proiect.

## Concepte

### Memory System
Fisiere `.md` salvate in `~/.claude/projects/.../memory/` — persistente intre conversatii.

| Tip | Cand il folosesti |
|-----|-------------------|
| `user` | Cine esti, preferinte personale |
| `feedback` | Ce ti-a placut / nu ti-a placut la Claude |
| `project` | Context proiect, decizii, deadline-uri |
| `reference` | Linkuri externe, unde gasesti informatii |

### CLAUDE.md
Fisier citit automat de Claude la startul oricarei conversatii din acel director.
Contine: structura proiectului, comenzi, conventii, context.

## Exercitii

### Ex 1 — Salveaza o memorie
> Spune lui Claude: "Retine ca prefer raspunsuri scurte"

**Ce inveti:** Claude scrie in `memory/`, creaza/actualizeaza `MEMORY.md`.

---

### Ex 2 — Creeaza CLAUDE.md
> Spune lui Claude: "Creeaza CLAUDE.md pentru acest proiect"

**Ce inveti:** Structura CLAUDE.md, ce informatii sunt utile.

---

### Ex 3 — Testeaza memoria
> Inchide si redeschide Claude, intreaba: "Ce stii despre mine?"

**Ce inveti:** Memoria persista intre conversatii.

---

### Ex 4 — Actualizeaza o memorie
> Spune lui Claude: "Schimba — de fapt prefer raspunsuri detaliate cu exemple"

**Ce inveti:** Claude actualizeaza memoria existenta, nu creeaza duplicate.

## Reset
```bash
python reset.py 2
```
