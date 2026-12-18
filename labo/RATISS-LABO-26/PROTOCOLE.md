# Protocole — cycle 26 : le transfert comme thermomètre

## L'idée

Dans la langue : un **transfert** est un retournement de polarité. C'est le geste d'une
recherche locale. Alors **le nombre de transferts nécessaires pour calmer une couche est une
température** : c'est le temps de relaxation du système.

En physique, près d'une transition de phase, ce temps **diverge** (*critical slowing down*).
Si la couche de triangles est un phénomène critique, le nombre de transferts doit **culminer au
bord**, là où la couche est à demi-pleine.

## Le dispositif

`n = 10..24`, épaisseur `δ = 3,5` à `6,0` par pas de `0,5`, `15` instances par point (graine
fixée). Trois mesures :

- **satisfiabilité exacte** (`DPLL` avec propagation unitaire, limite de nœuds) ;
- **nombre de transferts** : `WalkSAT` déterministe (bruit `0,3`, graine fixée), plafonné à
  `10·n` transferts ;
- **taux de réussite** de la recherche locale (instances calmées sous le plafond).

## Lots

- **A** (15) : le pic du nombre de transferts tombe à `± 0,5` de l'épaisseur où le taux de
  satisfiabilité passe par `0,5`. **C'est la loi de criticité, testée.**
- **B** (14) : le pic croît avec `n` (le temps de relaxation augmente avec la taille).
- **C** (15) : le taux de satisfiabilité décroît avec l'épaisseur.

## Cible, commande

- Total : `44`. Cible **44/44**.
- Commande : `python RATISS-LABO-26/transfert_thermometre.py`, CPU, < 240 s.

## Ce que le cycle doit trancher

Si le pic des transferts est au bord, alors **la difficulté est le temps de relaxation d'un
système critique** — et dans ta langue : *la couche résiste le plus quand elle est à demi-pleine*.
