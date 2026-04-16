# Ex 1 — Permissions: allow / deny / ask

## Sintaxa regulilor de permisiuni

```json
{
  "permissions": {
    "allow": ["Bash(git *)", "Read", "Edit(.claude)"],
    "deny":  ["Bash(rm -rf *)"],
    "ask":   ["Bash(curl *)"]
  }
}
```

**Reguli de matching:**
- `"Bash(git *)"` — orice comanda care incepe cu `git`
- `"Bash(python -m pytest)"` — exact aceasta comanda
- `"Read"` — toate operatiunile Read, fara restrictie
- `"Edit(.claude)"` — Edit doar in folderul .claude

## Exercitiu A — Allow git fara confirmare

> Spune lui Claude: "Adauga o regula care permite comenzile git fara confirmare,
> in settings local (nu in git)"

Adauga in `.claude/settings.local.json`:
```json
{
  "permissions": {
    "allow": ["Bash(git *)"]
  }
}
```

Testeaza: cere lui Claude sa ruleze `git status` — nu mai cere confirmare.

## Exercitiu B — Deny comenzi periculoase

> Spune lui Claude: "Blocheaza comenzile rm -rf si format in settings.json proiect"

```json
{
  "permissions": {
    "deny": ["Bash(rm -rf *)", "Bash(format *)"]
  }
}
```

Testeaza: cere lui Claude sa stearga un fisier cu `rm -rf` — trebuie blocat.

## Exercitiu C — Ask pentru curl

> Spune lui Claude: "Pune curl in zona ask — intreaba-ma mereu inainte"

```json
{
  "permissions": {
    "ask": ["Bash(curl *)"]
  }
}
```

## Exercitiu D — additionalDirectories

Implicit, Claude are acces doar la directorul de proiect.
Pentru acces la un director extern:

```json
{
  "permissions": {
    "additionalDirectories": ["C:/Users/CalinFlorea/Documents"]
  }
}
```

> Spune lui Claude: "Adauga C:/Temp ca director accesibil in settings local"

## Ierarhia allow/deny/ask

Ordinea de evaluare: `deny` > `allow` > `ask` > `default`

Daca o regula e in deny, nu poate fi overridden de allow.
