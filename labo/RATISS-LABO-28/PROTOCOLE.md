# Protocole — cycle 28 : lire le gel sans énumérer

## La question

Le cycle 27 a trouvé un invariant qui **prédit** la difficulté : le **backbone**, la fraction de
points figés dans toutes les solutions. Mais le lire exactement demande d'énumérer toutes les
solutions — `#P`-difficile. **Peut-on le lire en échantillonnant ?**

C'est le geste de la physique : on estime un paramètre d'ordre en échantillonnant des
configurations. Ici : on estime le gel en échantillonnant des **solutions**.

## L'estimateur

Pour `k` solutions tirées au hasard, on déclare « figé » tout point qui prend **la même
polarité dans les `k`**. Deux faits, tous deux démontrables :

- **c'est toujours une surestimation** : un point figé dans toutes les solutions l'est dans les
  `k` tirées, donc `est(k) ≥ exact` ;
- **c'est décroissant en `k`** : ajouter un tirage ne peut que **casser** des accords, donc
  `est(k+1) ≤ est(k)`.

## Le dispositif

`n = 10..14`, épaisseur `δ = 4,0 ; 4,5 ; 5,0 ; 5,5`, `10` instances par point (graine fixée).
Pour chaque couche : toutes les solutions (énumération), le backbone exact, et les estimations
`est(k)` pour `k = 1, 2, 4, 8, 16, 32`. On mesure ensuite la corrélation avec le temps de
relaxation, **par épaisseur**, pour chaque `k`.

## Lots

- **A** (240) : `est(k) ≥ exact` pour toutes les couches et tous les `k`.
- **B** (200) : `est(k+1) ≤ est(k)`.
- **C** (4) : à `k = 32`, la corrélation est plus proche de celle du backbone exact qu'à `k = 1`.

## Cible, commande

- Total : `444`. Cible **444/444**.
- Commande : `python RATISS-LABO-28/gel_echantillonne.py`, CPU, < 280 s.

## Ce que le cycle produit

La **courbe de convergence** : corrélation en fonction de `k`. Elle dit **combien de solutions
il faut lire** pour voir le gel — et donc si l'invariant du cycle 27 est utilisable ou seulement
contemplable.
