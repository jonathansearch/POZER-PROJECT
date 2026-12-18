# Protocole v3 — cycle 11 : deux bugs de conception révélés par le premier lancement

`RESULTATS-ECHEC-01.txt` : **1 860/1 868**, 8 échecs. Ils ne viennent pas des moteurs mais
de deux décisions de conception que j'avais prises trop vite.

## Bug 1 — l'ordre de la liste d'arêtes porte de l'information

`P8` attendait `[(0,1)]` et le parseur a répondu `[]`. Cause : `aretes` **triait** les
arêtes (`sorted(set(...))`), alors que `poids(G, sommets(...), aretes(w1,w2,...))` associe
les poids **par position**. Le poids `1` destiné à l'arête `0-2` est parti sur l'arête
`1-2` après tri. Le graphe obtenu n'était pas celui qui était écrit.

Correction : la liste d'arêtes **conserve l'ordre de déclaration** (dédoublonnée, ordre
préservé). Règle de langage à retenir : dès qu'un poids est attaché positionnellement,
l'ordre de la liste est une donnée, pas un détail d'affichage. C'est exactement
l'avertissement du Grand Livre sur « orientation, poids, unités ».

## Bug 2 — `aretes(0-1)` ne dit pas combien de sommets existent

`NR4 1` attendait `β₀ = 3` (une arête et deux sommets isolés sur 4 sommets déclarés) et le
parseur a répondu `1` : avec `n = max + 1`, `aretes(0-1)` décrit un graphe à **deux**
sommets. Les sommets isolés n'existaient pas.

Correction de grammaire : `aretes` accepte un **nombre de sommets en tête**.

```text
aretes(4, 0-1, 1-2)     quatre sommets déclarés, deux arêtes
aretes(0-1, 1-2)        raccourci : n = max(sommets) + 1
vide(4)                 quatre sommets, aucune arête
```

Le lot de non-régression utilise donc `aretes(4, ...)` et `vide(4)`.

## Ce qui ne change pas

- Les 22 programmes fixés, les 8 codes d'erreur et les 1 868 contrôles : la cible est
  identique. Seule la grammaire a été précisée pour que les programmes décrivent
  réellement les objets voulus.
- Aucun moteur des cycles 07, 08, 09 n'est modifié.
