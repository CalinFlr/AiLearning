# Ex 5 — Sessions: Resume si Fork

## Ce inveti

Sesiunile Claude Code au ID-uri unice si pot fi:
- **Resume**: continuate exact de unde s-au oprit
- **Fork**: copiate pentru a explora o ramura alternativa

## Sessions Resume

### De ce e util

Fara resume: pierzi contextul de lucru cand inchizi terminalul.
Cu resume: continui exact cu acelasi context, aceleasi fisiere discutate.

### Cum functionezi

```bash
# Listeaza sesiunile recente
claude sessions list

# Reia cea mai recenta sesiune
claude --resume

# Reia o sesiune specifica dupa ID
claude --resume <session-id>
```

### Exercitiu

1. Incepe o conversatie cu Claude si lucreaza la calculator.py
2. Inchide terminalul (`Ctrl+C`)
3. Redeschide si ruleaza `claude --resume`
4. Verifica: Claude stie unde erati in conversatie

### Ce se pastreaza la resume

- Toata conversatia anterioara (mesaje + tool calls)
- Contextul fisierelor discutate
- Planurile in curs

### Ce NU se pastreaza

- Procese background (Monitor/Bash run_in_background)
- Job-uri CronCreate non-durable
- Tool calls in curs de executie

---

## Sessions Fork

### De ce e util

Fork = copiezi o sesiune la un punct in timp.
Util pentru: "vreau sa incerc o alta abordare fara sa pierd ce am"

### Cum functionezi

```bash
# Fork din sesiunea curenta
claude --fork

# Fork dintr-o sesiune specifica
claude --fork <session-id>
```

### Pattern Fork vs Resume

```
Sesiunea originala: A → B → C → D
                              ↓
Fork la C:                    C' → D' → E'  (abordare alternativa)
                              ↓
Resume original:              C → D → E → F  (continua original)
```

### Exercitiu

1. Incepe o sesiune si adauga `putere(a, b)` in calculator.py
2. Ruleaza `claude --fork`
3. In fork: incearca sa implementezi `putere` cu recursie
4. Inchide fork-ul
5. Resume original: implementeaza `putere` iterativ
6. Compara cele doua abordari

---

## /compact — Comprima contextul manual

### De ce e util

Contextul (conversatia) are o limita de dimensiune.
Claude compacteaza automat cand ajunge la limita, dar poti face si manual.

### Cand sa compactezi manual

- Inainte de o noua sarcina mare (elibereaza spatiu)
- Dupa ce ai terminat o faza si vrei sa pastrezi doar esenta
- Cand conversatia a deviat si vrei sa "resetezi" focusul

### Cum functionezi

In conversatia cu Claude, scrie:
```
/compact
```

Claude va crea un rezumat al conversatiei si va continua cu acel rezumat
in loc de toata istoria completa.

### Exercitiu

1. Poarta o conversatie lunga cu Claude (5-10 mesaje)
2. Scrie `/compact`
3. Observa: Claude confirma compactarea
4. Continua conversatia — Claude inca stie contextul esential
5. Intreaba: "Ce am discutat inainte de compact?"

### Diferenta compact automat vs manual

| Compact automat | /compact manual |
|----------------|-----------------|
| La ~80% din limita | Oricand doresti |
| Rezumat generat automat | Rezumat generat acum |
| Continuare transparenta | Tu controlezi momentul |
| Nu iti cere permisiunea | Initiativa ta |

---

## Rezumat sesiuni

```bash
# Lista sesiuni
claude sessions list

# Resume ultima sesiune
claude --resume

# Fork din sesiunea curenta
claude --fork

# In conversatie: comprima manual
/compact
```
