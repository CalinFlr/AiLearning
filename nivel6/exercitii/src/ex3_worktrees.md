# Ex 3 — Worktrees: Izolare totala a agentilor

## Ce sunt Worktrees

Un worktree = o copie separata a repo-ului git pe un branch diferit.
Agentii care lucreaza in worktrees **nu se interfereaza** cu fisierele tale.

```
Repo principal (main branch):
  nivel1/exercitii/src/calculator.py  ← tu lucrezi aici

Worktree agent-A (branch: feature-A):
  nivel1/exercitii/src/calculator.py  ← Agent A modifica COPIA sa

Worktree agent-B (branch: feature-B):
  nivel1/exercitii/src/calculator.py  ← Agent B modifica COPIA sa

Dupa: merge branch-urile in main
```

## De ce e util

Fara worktrees: agentii modifica aceleasi fisiere → race conditions.
Cu worktrees: fiecare agent lucreaza pe copie izolata → safe.

## Cum functioneaza

```python
# Claude principal cere un worktree
EnterWorktree(branch="feature-validation")
# Returneaza: path catre worktree

# Lanseaza un agent in worktree
Agent(
    prompt=f"Lucreaza in {worktree_path}. Adauga validare in calculator.py",
    isolation="worktree"
)

# Cand agentul termina
ExitWorktree()
# Worktree-ul e curatat daca nu s-au facut modificari
```

## Exercitiu — Doi agenti pe branch-uri separate

> **Nota:** Exercitiul necesita un repo git. Initializeaza cu:
> ```
> cd C:/Workspace/AI_Learning && git init && git add . && git commit -m "initial"
> ```

> Spune lui Claude:
```
Folosind worktrees:
- Agent A pe branch "feature-type-hints": adauga type hints la calculator.py
- Agent B pe branch "feature-docstrings": adauga docstrings la calculator.py

Lanseaza-i in paralel, asteapta ambii, apoi merge branch-urile.
```

**Ce inveti:**
- Agentii modifica acelasi fisier fara sa se interfere
- Rezultatele se combina prin git merge
- Conflictele se rezolva manual daca e nevoie

## Worktree cu isolation: "worktree"

In Agent tool, parametrul `isolation="worktree"`:

```python
Agent(
    description="Add type hints",
    prompt="Adauga type hints la calculator.py",
    isolation="worktree"   # creeaza automat un worktree
)
```

Cu `isolation="worktree"`:
- Claude creeaza automat un branch si worktree
- Agentul lucreaza pe copie
- Daca nu face modificari: worktree sters automat
- Daca face modificari: path-ul si branch-ul sunt returnate

## Cand sa folosesti Worktrees

| Cu worktrees | Fara worktrees |
|-------------|---------------|
| Mai multi agenti pe acelasi fisier | Un singur agent |
| Experimente riscante | Modificari simple |
| Repo git existent | Proiect nou |
| Vrei sa poti da rollback usor | Modificarile sunt reversibile |

## Limitare

Worktrees necesita un **repo git initializat**.
Proiectul AI_Learning nu e un repo git → worktrees nu functioneaza direct.
Initializeaza git pentru a putea folosi worktrees.
