# FICHE — La parité : le même invariant, deux régimes de croissance

**RATISS Labs · cycle 23 · 16 décembre 2026**

---

## 1. L'invariant est partout (et il est gratuit)

Dans tout espace fini, **le nombre d'objets de degré impair est pair**. Si tu en tiens un, il
en existe un autre. C'est le même argument dans cinq disciplines :

| discipline | l'invariant | l'objet impair | ce que ça garantit |
|---|---|---|---|
| combinatoire | lemme des poignées de main | sommet de degré impair | un second sommet impair existe |
| théorie des jeux | théorème d'impair de Nash | équilibre de Nash | un équilibre existe (nombre impair, générique) |
| physique statistique | parité des configurations de bord | état fondamental | une configuration de bord existe |
| topologie | bord d'une variété | point de bord | le bord n'est pas vide |
| algorithmique | `PPA` / `PPAD` | « deuxième extrémité » | on peut la trouver |

**L'existence est gratuite.** Ce qui coûte, c'est la **recherche**. Et le coût ne dépend pas de
l'invariant : il dépend de la **taille de l'espace comparée à la taille de la description**.

## 2. Les deux régimes, mesurés

| `n` | explicite : longueur | longueur / bit | succinct : longueur | longueur / bit |
|---|---|---|---|---|
| 2 | 1 | 0,015 | 3 | 0,045 |
| 5 | 4 | 0,058 | 31 | 0,45 |
| 10 | 9 | 0,122 | 1 023 | 13,8 |
| 15 | 14 | 0,177 | 32 767 | 414 |
| 20 | 19 | 0,226 | 1 048 575 | **12 483** |
| 22 | 21 | 0,244 | 4 194 303 | 48 771 |

À `n = 20`, le coût **par bit de description** est `55 188` fois plus grand dans le régime
succinct. Même invariant, même garantie, même algorithme (suivre le chemin) — seule la
**compression** a changé.

## 3. La loi de croissance

```text
coût  =  Θ( taille de l'espace )
taille de l'espace  =  n            (description explicite, n bits)
                    =  2ⁿ           (description succincte, n bits)
```

Donc `coût / description = Θ(1)` dans le premier cas et `Θ(2ⁿ / n)` dans le second. **Ce n'est
pas la dimension qui est exponentielle : c'est l'espace qui est exponentiellement plus grand
que sa description.**

## 4. Pourquoi c'est transdisciplinaire — et pourquoi ça compte pour ton programme

Une **description courte d'un espace énorme** porte un nom différent dans chaque discipline :

| discipline | description courte | espace énorme |
|---|---|---|
| informatique | un circuit de taille `n` | `2ⁿ` configurations |
| physique | un hamiltonien **local** à `n` sites | `2ⁿ` états (le modèle t-J en est un) |
| économie | les règles d'un jeu | l'arbre des stratégies |
| biologie | le génome | l'espace des phénotypes |
| mathématiques | une formule | son ensemble de solutions |

**C'est le point qui manquait à ta démarche t-J** : le modèle t-J est une description **locale**
d'un espace **exponentiel**. Ce n'est pas un détail technique : c'est exactement le régime
succinct, donc celui où la parité garantit l'existence et où la recherche devient chère.

## 5. La synthèse — et elle unifie les deux moitiés du programme

Les cycles 16 à 18 ont trouvé un effondrement **géométrique** : le pont s'affaiblit quand la
dimension croît. Le cycle 23 trouve un effondrement **combinatoire** : le coût explose quand la
description se comprime. Les deux disent la même chose :

> **La difficulté vit dans l'écart entre la taille de la description et la taille de l'espace.**

- En géométrie, la description est `n` coordonnées, l'espace est un continuum : la borne
  `(n!·W)^{1/n}` s'effondre quand `n` croît.
- En combinatoire, la description est un circuit de `n` bits, l'espace a `2ⁿ` points : la
  marche coûte `2ⁿ`.

**Ce n'est donc pas « ça échoue à cause des dimensions exponentielles ».** C'est : **l'écart
description ↔ espace est la ressource rare, et tout invariant qui ne mesure pas cet écart ne
mesurera rien.** C'est la question à poser à toute idée neuve — plus précise que « ton
invariant est-il grand ? », et beaucoup plus précise que les trois barrières classiques.

## 6. Ce que cette fiche ne dit pas

Elle ne sépare pas `P` de `NP`. Elle ne prouve pas que `PPA` est difficile (la marche y est
linéaire). Elle dit une chose vérifiée par calcul : **le coût d'un argument de parité est la
taille de son espace**, et cette taille peut être exponentiellement plus grande que sa
description. C'est le mécanisme, pas la conclusion.
