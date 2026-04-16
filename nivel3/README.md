# Nivelul 3 — Permissions + Plan Mode

Invata controlul fin al ce poate Claude sa faca si cum sa planifice inainte sa actioneze.

## Structura
```
nivel3/
├── exercitii/
│   └── src/
│       ├── ex1_permissions.md
│       ├── ex2_defaultmode.md
│       └── ex3_plan_mode.md
└── README.md
```

## Concepte acoperite

| Feature | Exercitiu | Descriere |
|---------|-----------|-----------|
| Settings hierarchy | Ex 1 | user > project > local |
| allow/deny/ask rules | Ex 1 | permisiuni granulare |
| additionalDirectories | Ex 1 | directoare extra permise |
| defaultMode | Ex 2 | acceptEdits/auto/plan/dontAsk |
| Plan Mode (EnterPlanMode) | Ex 3 | Claude propune plan, tu aprobi |
| Auto mode | Ex 2 | ruleaza fara confirmare |

---

## Ierarhia settings

```
~/.claude/settings.json                              ← USER (global)
C:\Workspace\AI_Learning\.claude\settings.json       ← PROJECT
C:\Workspace\AI_Learning\.claude\settings.local.json ← LOCAL (gitignored)
```

Ordinea de incarcare: USER → PROJECT → LOCAL (ultimul castiga).

---

## Ex 1 — Permissions: allow/deny/ask

### Sintaxa regulilor

```json
{
  "permissions": {
    "allow": [
      "Bash(git *)",            // toate comenzile git
      "Bash(python -m pytest)", // exact aceasta comanda
      "Edit(.claude)",          // editare fisiere in .claude/
      "Read"                    // Read fara restrictii
    ],
    "deny": [
      "Bash(rm -rf *)",         // interzis complet
      "Bash(pip install *)"     // nu instala pachete
    ],
    "ask": [
      "Write(/etc/*)",          // intreaba inainte de /etc/
      "Bash(curl *)"            // intreaba la orice curl
    ]
  }
}
```

### Exercitiu A — Allow specific

> Spune lui Claude: "Adauga o regula care permite git status si git log fara confirmare"

Adauga in `.claude/settings.json`:
```json
{
  "permissions": {
    "allow": ["Bash(git status)", "Bash(git log *)"]
  }
}
```

### Exercitiu B — Deny destructiv

> Spune lui Claude: "Blocheaza orice comanda rm -rf"

```json
{
  "permissions": {
    "deny": ["Bash(rm -rf *)"]
  }
}
```

### Exercitiu C — additionalDirectories

Implicit, Claude poate accesa doar directorul de proiect.
`additionalDirectories` permite accesul la foldere suplimentare:

```json
{
  "permissions": {
    "additionalDirectories": [
      "C:/Users/CalinFlorea/Documents/notes"
    ]
  }
}
```

> Exercitiu: "Adauga C:/Temp ca director accesibil in settings.local.json"

---

## Ex 2 — defaultMode

`defaultMode` controleaza comportamentul implicit de permisiuni:

| Valoare | Comportament |
|---------|-------------|
| `"default"` | Claude cere confirmare pentru actiuni riscante |
| `"acceptEdits"` | Accepta Edit/Write automat, cere pentru Bash |
| `"auto"` | Ruleaza toate tool-urile fara confirmare |
| `"plan"` | Claude intra in Plan Mode automat |
| `"dontAsk"` | Nu intreaba niciodata (echivalent auto) |

### Exercitiu — Seteaza acceptEdits

In `.claude/settings.local.json` (personal, nu in git):
```json
{
  "permissions": {
    "defaultMode": "acceptEdits"
  }
}
```

> Spune lui Claude: "Seteaza defaultMode la acceptEdits in settings local"

Efect: Claude editeaza fisiere fara sa ceara permisiune, dar cere pentru Bash.

---

## Ex 3 — Plan Mode

### Ce este Plan Mode

In Plan Mode, Claude:
1. **Analizeaza** cererea ta
2. **Propune un plan** detaliat
3. **Asteapta aprobarea ta**
4. **Executa** abia dupa ce approvi

Util pentru taskuri complexe unde vrei sa stii ce urmeaza sa se intample.

### Cum activezi Plan Mode

**Varianta 1: Manual in conversatie**
```
/plan
```
Sau scrie `--plan` la inceputul mesajului.

**Varianta 2: defaultMode in settings**
```json
{
  "permissions": {
    "defaultMode": "plan"
  }
}
```
Claude intra automat in Plan Mode pentru fiecare cerere.

### Exercitiu A — Plan explicit

> Spune lui Claude (cu `/plan` la inceput):
```
/plan Refactorizeaza todo_manager.py:
- extrage logica de citire/scriere JSON intr-o clasa TodoStorage
- pastreaza functiile existente ca wrappers
- adauga type hints
```

Claude va propune planul. Tu poti:
- **Aprobi** si Claude executa
- **Modifica** planul inainte de executie
- **Refuzi** si ceri o alta abordare

### Exercitiu B — Plan Mode implicit

> Spune lui Claude: "Seteaza defaultMode la plan in settings.local.json"

Dupa aceea, **orice cerere complexa** va trece prin plan.
Testeaza:
```
Adauga validare la calculator.py — toate functiile sa arunce ValueError
pentru input non-numeric
```

Claude va propune mai intai un plan, nu va edita direct.

### Cand sa folosesti Plan Mode

- Refactorizari mari (mai multe fisiere)
- Taskuri cu consecinte greu de reversat
- Cand vrei sa intelegi ce urmeaza sa se intample
- Inainte de a lasa Claude sa ruleze in auto mode

---

## Reset
```bash
python reset.py 3
```
