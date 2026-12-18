# Protocole — cycle 25 : SAT comme phénomène, pas comme problème

## Le changement de posture

Jusqu'ici je traitais `SAT` comme un objet mathématique : un ensemble de solutions, une
dimension, un invariant. C'est ce qui m'a enfermé dans les problèmes déjà posés. Je le traite
maintenant comme un **phénomène**, et je le compare à d'autres phénomènes connus.

## La comparaison qui éclaire

Un réseau de contraintes qui devient impossible quand on serre : cela existe ailleurs.

| phénomène | le paramètre qu'on serre | la transition |
|---|---|---|
| eau ↔ glace | la température | seuil net, chaleur latente |
| percolation | la densité de liens | seuil `p_c`, apparition d'un amas infini |
| empilement de grains (jamming) | la densité | seuil de blocage |
| repliement des protéines | la température | transition de repliement |
| **3-SAT aléatoire** | **la densité `m/n` de triangles** | **seuil `≈ 4,267`** |

Et dans **tous** ces phénomènes, la même loi : **près du seuil, le système ralentit**. En
physique on l'appelle *critical slowing down* : le temps de relaxation diverge au point
critique. Si `SAT` est un phénomène de ce type, alors **la difficulté doit culminer au seuil**,
et pas ailleurs.

C'est une prédiction, et elle se mesure.

## Le dispositif

`n` variables, `m` triangles (clauses de trois littéraux), densité `δ = m/n` de `2` à `8` par
pas de `0,5`. `30` instances aléatoires par point (graine fixée). Deux mesures exactes :

- le **taux de satisfiabilité** (énumération des `2ⁿ` affectations) ;
- le **coût de recherche** : nombre de nœuds ouverts par un `DPLL` déterministe (propagation
  unitaire puis première variable libre).

## Lots

- **A** (10) : le taux de satisfiabilité décroît avec la densité, pour chaque `n`.
- **B** (10) : le pic de coût tombe dans la fenêtre `[4,0 ; 4,7]`, pour chaque `n`.
- **C** (20) : au pic, le coût dépasse `3 ×` celui des densités `2` et `7`.

## Cible, commande

- Total : `40`. Cible **40/40**.
- Commande : `python RATISS-LABO-25/sat_phenomene.py`, CPU, < 180 s.

## Ce que le cycle doit produire

La courbe du coût en fonction de la densité, et son pic. Si le pic est au seuil, alors la
structure cachée de `SAT` est la **criticité** — et la difficulté n'est pas dans la formule, elle
est **à la frontière entre deux phases**.
