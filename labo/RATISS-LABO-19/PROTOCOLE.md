# Protocole — cycle 19 : la mesure qui ne dépend pas de la dimension

## Le filtre du cycle 18

« Ton invariant survit-il quand la dimension croît ? » Le pont géométrique s'effondre parce que
la dimension entre dans la borne. Il faut donc une mesure **combinatoire**, sans géométrie.

## La mesure : le nombre de sous-fonctions

Pour `f : {0,1}ⁿ → {0,1}`, une **sous-fonction** est la restriction de `f` à une sous-face du
cube (on fixe certaines coordonnées, les autres restent libres). Soit `#sub(f)` leur nombre.

Deux faits, tous deux indépendants de toute dimension géométrique :

1. **Borne** : `profondeur(f) ≥ ⌈log₂ #sub(f)⌉`. Chaque feuille d'un arbre de décision est une
   sous-face ; deux sous-fonctions distinctes doivent aller dans deux sous-arbres distincts ;
   donc `#sub ≤ 2^profondeur`. C'est le comptage pur, celui qui **ne s'effondre pas** avec la
   dimension.
2. **Grandeur** : `#sub` est-il grand sur presque toutes les fonctions ? C'est exactement la
   condition de **Razborov–Rudich** pour une preuve « naturelle ».

## Lots

- **A — deux algorithmes indépendants** (276 contrôles). `#sub` calculé (i) par énumération
  des `3ⁿ` sous-faces, (ii) par la récursion
  `#sub(f) = |{f} ∪ #sub(f|_{x=0}) ∪ #sub(f|_{x=1})|`. Ils doivent coïncider pour **toutes**
  les fonctions à `n ≤ 3` (`4 + 16 + 256 = 276` fonctions).
- **B — la borne** (276 contrôles). `profondeur(f) ≥ ⌈log₂ #sub(f)⌉`, profondeur calculée
  exactement par recherche exhaustive sur les `n` variables.
- **C — la grandeur** (3 contrôles) : `#sub ≤ 3ⁿ` ; les deux constantes ont `#sub = 1` ;
  la fraction des fonctions à `n = 3` avec `#sub ≥ 2` vaut `254/256`.

## Cible, commande

- Total : `276 + 276 + 3 = 555`. Cible **555/555**, 0 échec.
- Commande : `python RATISS-LABO-19/sous_fonctions.py`, CPU, < 120 s.

## Ce que le cycle doit trancher

Si `#sub` est **grand sur presque tout** et **calculable facilement**, alors la mesure tombe
sous Razborov–Rudich : elle ne peut pas séparer `P` de `NP`. Le cycle ne se contentera pas de
citer la barrière : il la **mesurera**, et c'est la première fois qu'elle devient un nombre
dans ce registre.
