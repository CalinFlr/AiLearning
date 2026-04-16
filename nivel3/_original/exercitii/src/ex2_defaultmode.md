# Ex 2 — defaultMode: comportament implicit de permisiuni

## Valorile posibile

| Valoare | Comportament |
|---------|-------------|
| `"default"` | Cere confirmare pentru actiuni riscante (comportament normal) |
| `"acceptEdits"` | Accepta Edit/Write automat; cere pentru Bash |
| `"auto"` | Ruleaza toate tool-urile fara confirmare |
| `"plan"` | Intra automat in Plan Mode pentru fiecare cerere |
| `"dontAsk"` | Nu intreaba niciodata (sinonim cu auto) |

## Exercitiu A — acceptEdits (recomandat pentru development)

> Spune lui Claude: "Seteaza defaultMode la acceptEdits in settings local"

In `.claude/settings.local.json`:
```json
{
  "permissions": {
    "defaultMode": "acceptEdits"
  }
}
```

**Efect:** Claude editeaza fisiere fara sa ceara confirmare, dar Bash inca intreaba.
Ideal cand lucrezi la cod si accepti editarile dar vrei sa controlezi comenzile shell.

**Testeaza:**
- Cere lui Claude sa adauge un comentariu in calculator.py → face direct, fara sa intrebe
- Cere lui Claude sa ruleze `python calculator.py` → inca intreaba

## Exercitiu B — auto (pentru sesiuni lungi autonome)

```json
{
  "permissions": {
    "defaultMode": "auto"
  }
}
```

**Atentie:** Cu `auto`, Claude ruleaza orice fara confirmare.
Foloseste cu grija — potential sa modifice/stearga fisiere fara sa stii.

**Testeaza:** Cere lui Claude sa faca 5 modificari in calculator.py consecutiv — nu va intreba.

## Exercitiu C — Combinatie defaultMode + allow/deny

`defaultMode` si regulile allow/deny lucreaza impreuna:

```json
{
  "permissions": {
    "defaultMode": "acceptEdits",
    "allow": ["Bash(python -m pytest *)"],
    "deny":  ["Bash(rm *)"]
  }
}
```

Efect: editeaza liber, ruleaza pytest fara confirmare, blocheaza rm, cere pentru orice alt Bash.

## Unde sa pui defaultMode

- Restrictiv (`default`) → `.claude/settings.json` (project-wide)
- Permisiv (`acceptEdits`) → `.claude/settings.local.json` (personal, gitignored)
- Niciodata `auto` in settings.json (ar afecta toti colaboratorii)
