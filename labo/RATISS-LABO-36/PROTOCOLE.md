# Protocole — cycle 36 (sortie A) : le pont est-il seulement vrai ?

## Ce qu'on croit savoir

Le cycle 13 a établi : *« pour un arbre de décision linéaire à `k` feuilles, le nombre de
composantes `W(S)` de l'ensemble accepté vérifie `W ≤ 2^k` »*, d'où `k ≥ log₂ W`.

## Pourquoi il faut douter

L'argument invoqué était : *chaque feuille est convexe, donc connexe, donc `W ≤ 2^k`*. Mais il y a
un **saut** : la convexité d'une feuille donne la connexité dans `Rⁿ`, **pas** la connexité dans
le graphe du cube `{0,1}ⁿ` (arêtes entre points à distance de Hamming `1`). Deux points d'une même
feuille convexe peuvent être dans deux composantes différentes du cube.

**Donc l'énoncé n'est peut-être pas vrai.** Et c'est ça qu'il faut savoir avant de prouver quoi
que ce soit.

## La question, finie et computable

> Existe-t-il un arbre de décision linéaire à `k` feuilles dont l'ensemble accepté a
> **plus de `2^k` composantes** dans le graphe du cube ?

Si oui : **le pont est faux**, et le contre-exemple est un théorème.
Si non : le pont est soutenu, et il faut le prouver correctement.

## Le dispositif

`n = 3, 4, 5`. Arbres de décision linéaires **aléatoires** : à chaque nœud, une forme affine à
coefficients entiers dans `[-3, 3]`, seuil `0` ; profondeur `d = 1..4` ; `200` arbres par couple
`(n, d)`. Pour chaque arbre :

- l'ensemble accepté `S ⊆ {0,1}ⁿ` (les points qui tombent dans une feuille de sortie `1`) ;
- `W(S)` = nombre de composantes dans le graphe du cube ;
- comparaison à `2^k` (`k` = nombre de feuilles) **et** à `k`.

## Lots

- **A** : `W(S) ≤ 2^k` pour tous les arbres testés (le pont tel qu'énoncé au cycle 13).
- **B** : `W(S) ≤ k` (la version forte, suggérée par « feuille convexe »).
- **C** : signalement du **premier contre-exemple** trouvé, avec l'arbre et l'ensemble.

## Cible, commande

- Commande : `python RATISS-LABO-36/contre_exemple.py`, CPU, < 200 s.
