# Protocole — cycle 30 : le tamis à deux thermomètres, sur toute la batterie

## Le nouveau critère devient une machine

Le cycle 29 a établi la règle : **un résultat corrélationnel doit tenir avec deux thermomètres
différents**. Ce cycle en fait un **tamis systématique** : six invariants, deux thermomètres,
seize cellules, et l'on ne retient que ce qui passe.

## Les six invariants (tous calculables sans énumérer)

| # | invariant | ce que c'est dans la langue |
|---|---|---|
| 1 | `δ` | l'épaisseur de la couche |
| 2 | écart-type des occurrences | la **régularité** de la couche |
| 3 | points dans **un seul** triangle | les **points de bord** |
| 4 | **littéraux purs** | les points **forcés d'emblée** (règle du littéral pur) |
| 5 | gel estimé à `k = 16` | les **points figés** (cycle 28) |
| 6 | occurrence maximale | le **point le plus chargé** |

## Les deux thermomètres

- **T1 — départ au hasard** : transferts pour calmer une couche depuis une polarisation tirée.
- **T2 — perturbation → retour** : on part d'une solution, on retourne `n/5` polarités, on
  compte les transferts pour revenir à une solution (protocole des verres de spin).

## Le dispositif

`n ∈ {12, 14, 16, 18}` × `δ ∈ {3,0 ; 3,5 ; 4,0 ; 4,5}` × `8` couches = **128 couches**.
Pour chaque couple `(n, δ)` : corrélation de rang de chaque invariant avec **chaque**
thermomètre. **Survivant** = corrélation de **même signe** avec les deux thermomètres dans au
moins `3` cellules sur `4`.

## Lots

- **A** (768) : chaque invariant est invariant sous une permutation des points.
- **B** (128) : chaque littéral pur garde sa polarité dans **toutes** les solutions échantillonnées
  (fait démontrable : un littéral pur est forcé).
- **C** (1) : le tamis est appliqué et la liste des survivants est produite.

## Cible, commande

- Total : `897`. Cible **897/897**.
- Commande : `python RATISS-LABO-30/tamis.py`, CPU, < 280 s.
