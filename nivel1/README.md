# Nivelul 1 — Tools de baza + Web + Monitor

Invata toate tools-urile fundamentale de interactiune cu Claude Code.

## Structura
```
nivel1/
├── exercitii/     ← aici lucrezi
│   ├── src/
│   │   ├── calculator.py       ← Ex 1-4 (tools de baza)
│   │   ├── todo_manager.py     ← Ex 1-4 (tools de baza)
│   │   ├── config.py
│   │   ├── test_calculator.py
│   │   ├── ex5_webfetch.md    ← Ex 5 (WebFetch)
│   │   ├── ex6_websearch.md   ← Ex 6 (WebSearch)
│   │   ├── ex7_monitor.md     ← Ex 7 (Monitor)
│   │   └── ex8_ask_user.md   ← Ex 8 (AskUserQuestion)
│   ├── data/
│   │   ├── todos.json
│   │   └── sample_data.json
│   └── scripts/
│       ├── analiza.py
│       └── background_task.py  ← pentru Ex 7
└── _original/     ← backup (nu modifica!)
```

## Tools acoperite

| Tool | Exercitiu | Descriere |
|------|-----------|-----------|
| Glob | Ex 1 | Gaseste fisiere dupa pattern |
| Grep | Ex 2 | Cauta continut in fisiere |
| Read + Edit | Ex 3 | Citeste si modifica cod |
| Bash + Write | Ex 4 | Ruleaza cod, creeaza fisiere |
| WebFetch | Ex 5 | Fetch URL-uri si pagini web |
| WebSearch | Ex 6 | Cauta pe web |
| Monitor | Ex 7 | Urmareste procese background |
| AskUserQuestion | Ex 8 | Pune intrebari cu optiuni |

---

## Ex 1 — Glob (cauta fisiere)

> Spune lui Claude: "Arata-mi toate fisierele Python din proiect"

**Ce inveti:** Pattern-uri glob (`**/*.py`), cautare recursiva.

Alte prompturi:
- "Gaseste toate fisierele JSON din nivel1"
- "Care fisiere Python au mai mult de 50 de linii?"

---

## Ex 2 — Grep (cauta in cod)

> Spune lui Claude: "Unde se foloseste json.load in proiect?"

**Ce inveti:** Cautare regex in continut, output cu numere de linie.

Alte prompturi:
- "Gaseste toate functiile definite in calculator.py"
- "Unde se trateaza erorile in todo_manager.py?"

---

## Ex 3 — Read + Edit (modifica cod)

> Spune lui Claude: "Adauga o functie putere(a, b) in calculator"

**Ce inveti:** Claude citeste inainte sa modifice, Edit face doar diff-ul.

Alte prompturi:
- "Adauga type hints la toate functiile din calculator.py"
- "Refactorizeaza incarcarea JSON din todo_manager.py intr-o functie separata"

---

## Ex 4 — Bash + Write (ruleaza si creeaza)

> Spune lui Claude: "Ruleaza testele si arata-mi rezultatul"

**Ce inveti:** Executie comenzi shell, rulare scripturi Python, creare fisiere noi.

Alte prompturi:
- "Creeaza un fisier nou config_test.py cu valorile pentru testing"
- "Ruleaza analiza.py si salveaza output-ul intr-un fisier"

---

## Ex 5 — WebFetch (documentatie on-demand)

> Citeste `src/ex5_webfetch.md` pentru instructiuni complete.

**Prompt de start:**
```
Citeste documentatia Python pentru pathlib
(https://docs.python.org/3/library/pathlib.html)
si verifica daca config.py foloseste corect Path.resolve().
```

---

## Ex 6 — WebSearch (research web)

> Citeste `src/ex6_websearch.md` pentru instructiuni complete.

**Prompt de start:**
```
Cauta "Python unittest vs pytest 2024"
si recomanda-mi care sa-l folosesc pentru test_calculator.py.
```

---

## Ex 7 — Monitor (procese background)

> Citeste `src/ex7_monitor.md` pentru instructiuni complete.

**Prompt de start:**
```
Porneste scripts/background_task.py in background
si urmareste-i progresul. Anunta-ma cand termina.
```

---

## Ex 8 — AskUserQuestion (clarificari interactive)

> Citeste `src/ex8_ask_user.md` pentru instructiuni complete.

**Prompt de start:**
```
Vreau sa adaug teste pentru todo_manager.py.
Inainte sa incepi, intreaba-ma ce framework prefer
si cat de detaliate sa fie testele.
```

---

## Reset

```bash
python reset.py 1
```
Reseteaza `exercitii/` la starea initiala (din `_original/`).
