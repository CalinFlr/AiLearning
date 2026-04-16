# Nivelul 1 — Claude Code Basics

Invata cele 4 tools fundamentale: **Glob**, **Grep**, **Read+Edit**, **Bash**.

## Structura
```
nivel1/
├── exercitii/     ← aici lucrezi
│   ├── src/
│   │   ├── calculator.py
│   │   └── todo_manager.py
│   ├── data/
│   │   └── sample_data.json
│   └── scripts/
│       └── analiza.py
└── _original/     ← backup (nu modifica!)
```

## Exercitii

### Ex 1 — Glob (cauta fisiere)
> Spune lui Claude: "Arata-mi toate fisierele Python din proiect"

**Ce inveti:** Pattern-uri glob (`**/*.py`), cautare recursiva.

---

### Ex 2 — Grep (cauta in cod)
> Spune lui Claude: "Unde se foloseste json.load in proiect?"

**Ce inveti:** Cautare regex in continut, output cu numere de linie.

---

### Ex 3 — Read + Edit (modifica cod)
> Spune lui Claude: "Adauga o functie putere(a, b) in calculator"

**Ce inveti:** Claude citeste inainte sa modifice, Edit face doar diff-ul.

---

### Ex 4 — Bash (ruleaza cod)
> Spune lui Claude: "Ruleaza calculatorul si arata-mi output-ul"

**Ce inveti:** Executie comenzi shell, rulare scripturi Python.

---

## Reset
```bash
python reset.py 1
```
Reseteaza `exercitii/` la starea initiala (din `_original/`).
