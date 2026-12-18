# Protocole — cycle 33 : classer, pas corréler

## Le changement d'angle

Huit familles d'invariants ont échoué en **corrélation de rang**. Mais corréler et **classer** ne
sont pas la même chose : un invariant peut ne pas ordonner finement et **séparer grossièrement**.
La question pratique — *« puis-je savoir si cette couche va être dure, sans la chercher ? »* — est
une question de **classification**, pas de corrélation.

## Le dispositif

- `n = 12..16`, `δ ∈ {2,5 ; 3,0 ; 3,5}`, `12` couches par cellule → `180` couches.
- Pour chaque couche : le temps de relaxation (`T2`, perturbation → retour) et **huit**
  invariants bon marché (dont un **constant** par cellule, qui sert de témoin).
- **Contrôle de l'épaisseur** : la difficulté est **rangée à l'intérieur de chaque cellule**, donc
  l'épaisseur ne peut pas servir de raccourci.
- Étiquette « dure » = tiers supérieur du rang dans sa cellule.
- **Séparation entraînement / test** (`50 / 50`, graine fixée). Le seuil est choisi **sur
  l'entraînement seulement**, puis appliqué au test.
- Métrique : **exactitude équilibrée** (`(TPR + TNR) / 2`), dont la valeur au hasard est `0,5`.

## Lots

- **A** (1) : l'invariant **constant** donne exactement `0,5` au test. C'est le témoin : si ce
  n'est pas `0,5`, la métrique est mal calculée.
- **B** (8) : le seuil appliqué au test est bien celui choisi sur l'entraînement (recalcul
  indépendant).
- **C** (8) : exactitude équilibrée au test, par invariant.

## Cible, commande

- Commande : `python RATISS-LABO-33/classer.py`, CPU, < 280 s.

## Ce que le cycle tranche

Si un invariant bon marché dépasse nettement `0,5` **au test**, alors **la difficulté se lit sans
chercher** — même grossièrement. Et ce serait le premier objet utilisable du programme.
