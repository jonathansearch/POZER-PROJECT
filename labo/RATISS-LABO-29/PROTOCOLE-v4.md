# Protocole v4 — cycle 29 : le filtre éliminait tout

`RESULTATS-ECHEC-03.txt` : **91/91**, aucun groupe encore.

## La faute

Je n'acceptais une couche que si l'énumérateur trouvait **au moins 8 solutions**. Or aux
épaisseurs `4,0` à `5,0`, les couches satisfiables en ont **très peu** (souvent 1 à 3). Le filtre
supprimait donc presque tout, et la mesure portait sur un désert.

## La correction

- épaisseurs descendues à `3,0 ; 3,5 ; 4,0` — là où les couches ont **beaucoup** de solutions,
  donc là où le gel a un sens statistique ;
- seuil de solutions ramené à `4` (en dessous, le gel est presque toujours total et ne
  discrimine rien).

C'est la bonne zone : le gel n'est intéressant que là où l'espace des solutions est **assez
riche** pour que la fraction de points figés varie d'une couche à l'autre.
