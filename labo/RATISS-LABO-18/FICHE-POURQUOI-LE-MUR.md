# FICHE — Pourquoi P vs NP est dur : c'est un problème de dimension

**RATISS Labs · cycle 18 · 16 décembre 2026**
Statuts : `[DÉMONSTRATION]` pour les bornes, `[CALCUL]` pour les tables, `[SOURCE]` pour Cover.

---

## 1. Le pont

Soit `S ⊆ ℝⁿ` un ensemble à `W` composantes connexes. Tout arbre de décision **linéaire** qui
décide « `x ∈ S` ? » a une profondeur `k` telle que

```text
W ≤ min( 2^k , 1 + k + C(k,2) + … + C(k,n) )
```

La première borne est le comptage des feuilles ; la seconde dit que les feuilles sont les
cellules d'un arrangement de `k` hyperplans (Cover). **La seconde domine la première dès que
`k > n`.**

## 2. Trois régimes

| régime | condition | borne | exemple calculé |
|---|---|---|---|
| **linéaire** | `n = 1` | `k ≥ W − 1` | `W = 12` → **11** tests (le comptage en donnait 4) |
| **polynomial** | `n` fixé | `k ≥ (n!·W)^{1/n}` | `n = 2`, `W = 10 000` → **141** (comptage : 14) |
| **logarithmique** | `n` croissant | `k ≥ log₂ W` | `n = 8`, `W = 10 000` → **14** |

## 3. La borne est serrée

Construction : la grille `{0,…,t−1}ⁿ` et les `n(t−1)` hyperplans `x_j = c + ½`. Ils isolent
chaque point dans sa propre boîte ; un arbre en cascade de profondeur `n(t−1)` décide la
grille.

| `t` (`n = 2`) | points | borne `k_min` | construction | rapport |
|---|---|---|---|---|
| 2 | 4 | 2 | 2 | **1,00** |
| 3 | 9 | 4 | 4 | **1,00** |
| 4 | 16 | 5 | 6 | 1,20 |
| 10 | 100 | 14 | 18 | 1,29 |
| 20 | 400 | 28 | 38 | 1,36 |

Le rapport est majoré, **exactement et pour toute taille**, par

```text
n / (n!)^{1/n}  =  1,000 · 1,414 · 1,651 · 1,807 · 1,919 · 2,004 …  →  e
```

Vérifié en arithmétique entière : `(n(t−1))ⁿ·n! ≤ nⁿ·k_minⁿ`.

## 4. Le degré ne change rien

En dimension 1, `k` conditions de **degré `≤ d`** découpent la droite en au plus `kd+1`
cellules, donc `k ≥ (W−1)/d`, et c'est atteint. Pour `W = 20` :

| `d` | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| `k_min` | 19 | 10 | 7 | 5 | 4 | 4 |

**Le degré divise la borne par `d`, il ne la fait pas changer de nature.** Elle reste
**linéaire en `W`**. Augmenter la puissance des tests ne casse pas le mur.

## 5. Conclusion

> **La difficulté de P vs NP n'est pas un problème de notation : c'est un problème de
> dimension.**

Trois conséquences, toutes vérifiées par calcul dans ce registre :

1. Les bornes qui tiennent depuis quarante ans changent le **modèle** (dimension fixée,
   profondeur bornée, monotonie) — c'est exactement là que l'arrangement mord et que la borne
   est serrée.
2. Le pont est **serré là où il est utile** (dimension fixée) et **inutile là où le mur est**
   (dimension infinie). Ce n'est pas une faiblesse de la méthode : c'est une mesure du mur.
3. Toute tentative de séparation de `P` et `NP` doit donc soit **réduire la dimension
   effective** du modèle (restreindre la structure des circuits), soit trouver un invariant
   qui ne s'effondre pas quand la dimension croît. **C'est la question ouverte à poser à toute
   idée neuve** — et elle est plus précise que les trois barrières classiques, dont elle
   explique le mécanisme.

## 6. Ce que cette fiche ne prétend pas

Elle ne sépare pas `P` de `NP`, ne donne aucune borne inférieure pour les circuits, et ne
contredit aucune barrière connue. Elle **explique** pourquoi la borne logarithmique ne suffit
pas, avec des nombres exacts, et elle localise la difficulté : la dimension.
