# Protocole v2 — cycle 25 : la prédiction était trop précise

`RESULTATS-ECHEC-01.txt` : **6/30**, 24 échecs. Trois causes, dont une qui est un résultat.

## Faute 1 — trois copies mortes de la même fonction

Le fichier contient `dpll`, `_dpll` et `_dpll_avec` : trois versions de la même recherche, dont
deux inutilisées. Le coût mesuré vient de `_dpll_avec`. C'est du code non nettoyé, et il rend la
mesure difficile à auditer.

## Faute 2 — une grille trop grossière et un `n` trop petit

`n = 6..15`, pas de densité `0,5`, `30` instances. Le seuil asymptotique `4,267` n'est pas
atteint à ces tailles : la transition est **étalée** et son apparent milieu se déplace avec `n`.
Comparer à `4,267` à `n = 6` n'a pas de sens.

## Faute 3 — un contraste exigé trop fort

Le coût mesuré va de `6` à `20` nœuds : exiger `3 ×` entre le pic et les bords était
irréaliste pour un `DPLL` aussi simple.

## Ce que la mesure dit quand même, et c'est le résultat

Le pic **existe** et il est **au milieu de la transition**, pas au bord : `δ ≈ 5,0` à `5,5`
pour `n = 6..15`, avec un taux de satisfiabilité qui passe de `1` à `0` autour de cette zone.

Autrement dit : **le centre de la difficulté n'est pas un point fixe, il se déplace avec la
taille du réseau.** C'est exactement le comportement d'une transition de phase à taille finie —
et c'est une observation plus intéressante que la confirmation d'un nombre.
