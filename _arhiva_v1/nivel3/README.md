# Nivelul 3 — Hooks & Automation

Invata cum sa automatizezi actiuni in Claude Code folosind hooks.

## Concepte cheie

### Ce sunt hooks?
Comenzi shell sau agenti AI care ruleaza automat la anumite evenimente.
Configurate in `settings.json` — NU in memoria Claude.

### Ierarhia settings (IMPORTANT!)
```
~/.claude/settings.json                    ← USER (global, toate proiectele)
C:\Workspace\AI_Learning\.claude\settings.json  ← PROJECT (doar AI_Learning)
C:\Workspace\AI_Learning\.claude\settings.local.json ← LOCAL (tu, nu in git)
```

**Regula de baza:** Pune hook-ul acolo unde are sens sa ruleze.
- Hook global (ex: "Gata sefu'") → `~/.claude/settings.json`
- Hook specific proiectului (ex: test runner) → `.claude/settings.json`
- Hook personal care nu merge in git → `.claude/settings.local.json`

### Tipuri de hooks
| Event | Cand ruleaza |
|-------|-------------|
| `Stop` | Cand Claude termina raspunsul |
| `PostToolUse` | Dupa ce Claude foloseste un tool |
| `PreToolUse` | Inainte ca Claude sa foloseasca un tool |
| `SessionStart` | La inceputul sesiunii |

### Tipuri de actiuni
| Tip | Ce face |
|-----|---------|
| `command` | Ruleaza un script shell |
| `prompt` | Un model AI ia o decizie DA/NU |
| `agent` | Un agent AI ruleaza cu tools proprii |

## Hooks configurate in AI_Learning

### Hook global (`~/.claude/settings.json`)
```json
"Stop": [{ "hooks": [{ "type": "command", "command": "echo ..." }] }]
```
Afiseaza "Gata sefu'" cand Claude termina.

### Hook proiect (`.claude/settings.json`)
```json
"PostToolUse": [{ "matcher": "Edit|Write", "hooks": [{ "type": "agent", ... }] }]
```
Ruleaza testele automat dupa fiecare editare Python.

## Exercitii

### Ex 1 — Hook simplu (Stop)
> Spune lui Claude: "Seteaza un hook care afiseaza 'Gata sefu' cand Claude termina"
**Ce inveti:** Configurare hook in settings.json, tipul `command`, evenimentul `Stop`.

### Ex 2 — Hook agent (PostToolUse)
> Spune lui Claude: "Fa un hook care ruleaza testele automat dupa fiecare editare"
**Ce inveti:** Tipul `agent`, matcher, cum agentul raporteaza inapoi.

### Ex 3 — Ierarhie (mutare hook)
> Spune lui Claude: "Muta hook-ul de test runner la nivel de proiect"
**Ce inveti:** Diferenta USER vs PROJECT vs LOCAL settings.

## Reset
```bash
python reset.py 3
```
