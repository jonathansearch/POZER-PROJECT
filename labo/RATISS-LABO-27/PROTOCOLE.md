# Protocole — cycle 27 : le backbone prédit-il la difficulté ?

## La question, et pourquoi elle est la bonne

Le cycle 26 a montré que la difficulté ne suit pas l'épaisseur : elle vit au **bord de
viscosité**, pas au bord d'impossibilité. Il faut donc un invariant qui mesure **la structure
de l'espace des solutions**, pas la taille de l'instance.

En physique des verres, cet invariant existe : le **backbone** — l'ensemble des points qui
prennent **la même polarité dans toutes les solutions**. Sa fraction mesure le degré de
**gel** de la couche. Quand la couche gèle, le backbone grandit et la recherche se bloque.

**La question testée : à épaisseur égale, les couches à gros backbone sont-elles les plus
difficiles ?** Si oui, le backbone est l'invariant cherché — et il mesure une **distance au
bord**, pas une taille.

## Le dispositif

`n = 8..13`, épaisseur `δ = 3,5` à `6,0` par pas de `0,5`, `12` instances par point (graine
fixée). Trois grandeurs par instance :

- **nombre de solutions** (comptage exact par `DPLL`) → entropie `log₂(#)/n` ;
- **backbone** : fraction des points figés dans toutes les solutions (exact) ;
- **temps de relaxation** : transferts de `WalkSAT` sur une course qui aboutit.

## Lots

- **A** (432) : le backbone est invariant sous une permutation des points.
- **B** (432) : le nombre de solutions par `DPLL` égale le nombre obtenu par énumération.
- **C** (6) : **à épaisseur fixée**, la corrélation de rang entre backbone et temps de
  relaxation est **positive**. C'est le test décisif.

## Cible, commande

- Total : `870`. Cible **870/870**.
- Commande : `python RATISS-LABO-27/backbone.py`, CPU, < 280 s.

## Ce que le cycle tranche

Si `C` tient, alors **le backbone est le premier invariant de ce programme qui prédit la
difficulté** — et il la prédit par la structure de l'espace des solutions, pas par la taille.
