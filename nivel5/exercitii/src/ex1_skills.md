# Ex 1 — Skills: Slash Commands Custom

## Ce este un skill

Un skill = fisier `.md` in `.claude/skills/` care defineste o comanda `/nume`.
Cand scrii `/nume argument`, Claude primeste skill-ul ca instructiuni si executa.

**Skill existent in proiect:** `/reset-nivel` (`.claude/skills/reset-nivel.md`)

Testeaza acum: `/reset-nivel` (fara argument) — Claude va intreba ce nivel.

## Structura unui skill

```markdown
---
(frontmatter optional)
---

# nume-skill

Descriere scurta ce face.

## Utilizare
/nume-skill [argumente]

## Instructiuni
Pasii pe care Claude trebuie sa ii urmeze.
Foloseste $ARGUMENTS pentru argumentele primite de la utilizator.
```

## Exercitiu A — Creeaza skill /audit-nivel

> Spune lui Claude: "Creeaza un skill /audit-nivel care verifica daca
> exercitiile unui nivel sunt complete"

Locatie: `.claude/skills/audit-nivel.md`

Skill-ul trebuie sa:
1. Primeasca numarul nivelului ca argument
2. Listeze fisierele din `nivel{N}/exercitii/src/`
3. Verifice daca testele (daca exista) trec
4. Raporteze ce lipseste

Testeaza: `/audit-nivel 1`

## Exercitiu B — Skill cu logica conditionala

> Creeaza `/summary-proiect` care genereaza un rezumat al intregului proiect:
> - Cate niveluri exista
> - Ce exercitii are fiecare
> - Care niveluri au teste care trec

```markdown
# summary-proiect

Genereaza un rezumat al proiectului AI_Learning.

## Instructiuni
1. Citeste README-urile din nivel1/ pana la nivel9/
2. Listeaza pentru fiecare: ce tool-uri/concepte invata
3. Verifica daca nivel1 are teste care trec (python -m pytest)
4. Afiseaza un tabel: Nivel | Subiect | Status
```

## Locatii pentru skills

| Locatie | Scope | Cand |
|---------|-------|------|
| `.claude/skills/` | Doar acest proiect | Skills specifice proiectului |
| `~/.claude/skills/` | Toate proiectele | Skills personale globale |

## Reguli importante

1. Numele fisierului = numele comenzii (fara slash, fara `.md`)
2. Skills sunt incarcate automat — nu trebuie restart
3. `$ARGUMENTS` = tot ce urmeza dupa `/skill-name`
4. Skills pot apela orice tool pe care Claude il are disponibil
5. Skill-ul e executat de Claude principal (nu un sub-agent)
