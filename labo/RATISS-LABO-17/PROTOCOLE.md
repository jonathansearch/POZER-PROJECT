# Protocole — cycle 17 : le pont est-il serré ? Construction et mesure

## La question

Le cycle 16 a donné une borne : un arbre de décision linéaire décidant `S ⊆ ℝⁿ` avec `W`
composantes a une profondeur `k` telle que `Σ_{i≤n}C(k,i) ≥ W`. Une borne n'est utile que si
elle est **atteignable**. Question : existe-t-il des problèmes où cette borne est **serrée** ?

Réponse : oui, et la construction est explicite — **la grille**.

## La construction

Soit `S = {0,1,…,t−1}ⁿ` (la grille de `tⁿ` points dans `ℝⁿ`) et les `n(t−1)` hyperplans
`x_j = c + ½` pour `c = 0..t−2`. Ils découpent `ℝⁿ` en `tⁿ` boîtes ouvertes, **chacune
contenant exactement un point de `S`**. Un arbre en cascade qui teste les intervalles de
chaque coordonnée a donc profondeur `n(t−1)` et `tⁿ` feuilles : il décide `S` exactement.

La borne dit : `k ≥ k_min(n, tⁿ)`, où `k_min` est le plus petit `k` tel que
`Σ_{i≤n}C(k,i) ≥ tⁿ`. On compare `k_min` et `n(t−1)`.

## Ce que le cycle vérifie

- **A (n = 1)** : `m` points sur une droite. `k_min = m−1` et la construction donne `m−1` :
  **serré exactement**, pour `m = 2..30`. `58` contrôles.
- **B (n = 2)** : grille `t×t`, `t = 2..20`. `k_min ≤ 2t−2` (la borne est valide) et
  `2t−2 ≤ 2·k_min` (elle est serrée à un facteur `2` près), plus la vérification que chaque
  boîte contient **au plus un** point. `57` contrôles.
- **C (n = 3)** : grille `t³`, `t = 2..10`, mêmes contrôles. `27` contrôles.
- **D (n = 1..6, t = 2..8)** : la construction `n(t−1)` est toujours `≤ 2·k_min`, et
  `(2·k_min)ⁿ ≥ n!·tⁿ` (la borne asymptotique `(n!·W)^{1/n}` à un facteur 2 près).
  `84` contrôles.

## Cible, commande

- Total : `58 + 57 + 27 + 84 = 226`. Cible **226/226**, 0 échec, calcul exact (entiers).
- Commande : `python RATISS-LABO-17/serre.py`, CPU, < 120 s.

## Ce que cela change pour le programme

Si la borne est serrée, alors le pont **n'est pas une curiosité** : il donne la complexité
exacte (à un facteur constant) d'une famille de problèmes en dimension fixée. C'est la
première fois que ce registre produit une borne **et** son témoin d'optimalité.
