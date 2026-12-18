# Script vidéo — « Monty Hall : la probabilité ne disparaît pas »

**Durée visée : 2 min 10.** Format : écran partagé (schéma + code + chiffres).

---

## L'accroche — 3 options

**① La plus courte (recommandée)**
> « Il reste deux portes. Une chance sur deux ? Pas si vite : **regardez où va la probabilité.** »

**② La plus intrigante**
> « La probabilité ne disparaît jamais. Elle **se déplace**. Et c'est tout le secret de Monty Hall. »

**③ La plus frontale**
> « Tout le monde dit 50/50. C'est faux — et ce n'est pas une question de maths, c'est une question
> de **savoir**. »

**Pourquoi ① est la meilleure :** elle pose la question que tout le monde se pose, et elle promet
une **image** (« où va la probabilité »), pas un calcul. On peut la tenir en 4 secondes.

---

## Plan, seconde par seconde

### 0:00 – 0:04 — L'accroche
**À l'écran :** trois portes fermées, une main qui en désigne une.
**Texte :** « Il reste deux portes. Une chance sur deux ? »

### 0:04 – 0:15 — Le décor
**À l'écran :** les trois portes s'ouvrent une par une : voiture, chèvre, chèvre.
**Voix :** « Une voiture, deux chèvres. Vous choisissez la porte A. »

```text
   ┌─────┐ ┌─────┐ ┌─────┐
   │ [A] │ │  B  │ │  C  │
   └─────┘ └─────┘ └─────┘
```

**Texte à l'écran :** `1/3` `1/3` `1/3` — **total = 1**

### 0:15 – 0:25 — La révélation
**À l'écran :** la porte C s'ouvre sur une chèvre. Les deux autres restent fermées.
**Voix :** « L'animateur ouvre C. Une chèvre. Il reste A et B. »

### 0:25 – 0:40 — **LE MOMENT CLÉ** (c'est là que la vidéo se gagne)
**À l'écran :** le `1/3` de la porte C **ne s'efface pas**. Il devient une **boule lumineuse** qui
flotte au-dessus de C.
**Voix :** « La probabilité de C ne disparaît pas. Elle **se conserve**. La seule question, c'est :
**où va-t-elle ?** »

**Texte :** `somme = 1` — **et elle le reste**

### 0:40 – 1:05 — Cas 1 : l'animateur **sait**
**À l'écran :** la boule quitte C et **tombe entièrement** sur B. Les valeurs passent de
`(1/3, 1/3, 1/3)` à `(1/3, 2/3, 0)`.
**Voix :** « L'animateur sait où est la voiture. Il ne pouvait donc **pas** ouvrir B. Toute la masse
de C va sur B. »

**Texte :** `TRANSFERT` → `changer gagne 2 fois sur 3`

### 1:05 – 1:25 — Cas 2 : il **ne sait pas**
**À l'écran :** la même boule, mais elle **se coupe en deux** et tombe à moitié sur A, à moitié
sur B. `(1/2, 1/2, 0)`.
**Voix :** « Maintenant, imaginez qu'il ouvre au hasard et tombe sur une chèvre par chance. Sa
masse se partage. **Une chance sur deux.** »

**Texte :** `DEMI-ROTATION` → `changer gagne 1 fois sur 2`

### 1:25 – 1:40 — Le verdict
**À l'écran :** les deux résultats côte à côte.
**Voix :** « Même départ. Même total. **Deux réponses.** La différence n'est pas le calcul : c'est
**ce que l'animateur savait**. »

**Texte :**
```text
TRANSFERT      (il sait)      -> 2/3
DEMI-ROTATION  (il ne sait pas) -> 1/2
```

### 1:40 – 1:55 — La simulation
**À l'écran :** le script qui tourne, `10 000` parties, les deux barres qui se remplissent.
**Texte :**
```text
animateur qui SAIT      : garder 33,8 %  |  changer 66,2 %
animateur qui NE SAIT PAS : garder 50,3 %  |  changer 49,7 %
```

**Voix :** « Dix mille parties. Le modèle et la simulation donnent la même chose. »

### 1:55 – 2:10 — L'avertissement + la chute
**À l'écran :** trois cases qui s'allument une par une.
```text
✓ il connaît la bonne porte
✓ il ouvre toujours une chèvre
✓ il propose toujours de changer
```
**Voix :** « Trois conditions. Si une seule tombe, le résultat change. **La simulation illustre ;
elle ne démontre pas.** »

**Chute :**
> « La probabilité ne disparaît pas. Elle se déplace. Et **elle va là où le savoir la pousse**. »

---

## Les URL exactes à filmer

| plan | URL |
|---|---|
| **0:04 → 0:25** (décor + révélation) | `visualisation-3d.html` — laisse tourner |
| **0:40 → 1:05** (cas 1, transfert) | `visualisation-3d.html?t=3600` — la balle part |
| **image fixe du transfert** | `visualisation-3d.html?t=4400&pause=1` |
| **1:05 → 1:25** (cas 2, demi-rotation) | `visualisation-3d.html?mode=demi&t=3600` |
| **1:25 → 1:40** (le verdict) | `visualisation-3d.html?t=7000` |
| **1:40 → 1:55** (la simulation) | cliquer sur « ▶ simuler 10 000 » |

**Le geste qui fait la vidéo :** ouvrir les deux onglets côte à côte — `?t=7000` et
`?mode=demi&t=7000` — et les montrer **en même temps**. C'est la comparaison qui frappe.

## Notes de production

| point | conseil |
|---|---|
| **la boule lumineuse** | c'est le seul effet spécial nécessaire. Elle porte toute la vidéo. |
| **les deux cas côte à côte** | à faire **en même temps** à l'écran, pas l'un après l'autre : c'est la comparaison qui frappe. |
| **ne pas dire « c'est contre-intuitif »** | tout le monde le dit. Dire **« regardez où va la masse »** est neuf. |
| **les chiffres** | arrondir à l'écran (`2/3`, `1/2`), garder les pourcentages exacts en petit. |
| **la durée** | si ça dépasse 2:30, couper le cas 2. Mais **pas** la boule lumineuse. |

## Ce qu'il ne faut **pas** dire

- ❌ « Les probabilités se répartissent » → ✅ « la masse **se conserve**, et elle **change de
  place** » ;
- ❌ « C'est parce qu'il y a plus de chances que la voiture soit dans les deux autres » → ✅ « la
  masse de la porte ouverte **doit aller quelque part** » ;
- ❌ « La simulation prouve que » → ✅ « la simulation **illustre** ; la preuve, c'est la
  contrainte ».
