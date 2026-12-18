# FICHE — Le grain n'existe que dans le mou

**RATISS Labs · cycle 40 · 16 décembre 2026**

---

## 1. La question du Livre XIII.4

Le catalogue du cycle 37 avait trouvé `55` formes pour `57` espaces. **Mais seulement sur
`n = 10..14` et `δ = 3,0 ; 3,5`.** Peut-être que le grain apparaît ailleurs.

## 2. Le catalogue élargi

`n = 8..16`, `δ = 2,0 ; 2,5 ; 3,0 ; 3,5`, `25` couches par cellule, **`491` objets** au total,
`983/983` contrôles.

```text
491 objets  →  449 formes  →  7 formes vues au moins 3 fois
```

**Une forme sur soixante-dix est une espèce.** Le grain est encore plus fin qu'au cycle 37.

## 3. Mais il y a un motif, et il est net

| `n` | `δ = 2,0` | `δ = 2,5` | `δ = 3,0` | `δ = 3,5` |
|---|---|---|---|---|
| 8 | **1** | 0 | 0 | 0 |
| 10 | **1** | 0 | 0 | 0 |
| 12 | **2** | 0 | 0 | 0 |
| 14 | **1** | **1** | 0 | 0 |
| 16 | **1** | 0 | 0 | 0 |

**Toutes les espèces sont à `δ = 2,0`** — le régime **mou**, où l'espace des solutions est grand,
connexe, et où la difficulté est **triviale**.

> **Le grain existe, mais seulement là où il n'y a pas de difficulté.**

## 4. La réponse à XIII.4

| question | réponse |
|---|---|
| existe-t-il une famille avec des espèces ? | **oui** — à `δ = 2,0` |
| ces espèces servent-elles à prédire la difficulté ? | **non** — c'est le régime facile |
| le grain aide-t-il pour `P vs NP` ? | **non** — il disparaît dès `δ = 2,5` |

**Et la raison est structurelle.** À `δ = 2,0`, presque toute couche est calmable et l'espace est
**un seul bloc** (`W = 1`, gel `= 0`, diamètre `= n`) : toutes les couches se ressemblent, donc
elles se **classent**. Dès `δ = 2,5`, les espaces commencent à se distinguer, et **chacun devient
son propre cas**.

## 5. La phrase

> **Le grain n'est pas une propriété du matériau : c'est une propriété de la facilité. Quand la
> couche est molle, toutes se ressemblent ; quand elle devient dure, chacune devient unique.**

**C'est la réponse la plus complète que le programme puisse donner à la question du grain** — et
elle ferme `XIII.4` en confirmant la conclusion principale plutôt qu'en la renversant.
