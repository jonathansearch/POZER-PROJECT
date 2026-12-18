# Protocole v2 — cycle 30 : un littéral pur n'est pas forcé

`RESULTATS-ECHEC-01.txt` : **153/161**, 8 échecs au lot `B`.

## La faute est dans l'énoncé, pas dans le code

J'avais écrit : « chaque littéral pur garde sa polarité dans **toutes** les solutions ». **C'est
faux.** Un littéral pur est un point qui n'apparaît que d'un côté : la règle du littéral pur dit
qu'on **peut** le fixer sans perdre de solution, pas qu'il est **forcé** dans toutes.

Contre-exemple immédiat : la couche `(x ∨ y)` — `x` et `y` sont purs, et `(x=Faux, y=Vrai)` est
une solution où `x` ne prend pas sa polarité pure.

## Le contrôle correct

La règle du littéral pur est **valide** au sens suivant : assigner le littéral pur à sa polarité
**satisfait toutes les clauses qui le contiennent**. C'est cela qu'on vérifie — un contrôle réel
de l'implémentation de la règle, et non une propriété inventée.

## Ce que le cycle a produit, et c'est le résultat

**Aucun des six invariants ne survit au tamis.** Détail plus bas. Le contrôle faux est corrigé,
le verdict négatif tient.
