# Protocole préfixé — cycle 11 : parseur commun typé, un langage, plusieurs moteurs

## Question

La partie IV demande « un format exécutable typé ou une représentation intermédiaire, puis
des exemples réels ». Aujourd'hui chaque cycle a son moteur et sa syntaxe : `equations.py`,
`pont.py`, `radicaux.py`, `sous_niveaux.py`, `persistance_drapeau.py`, `polygones.py`,
`unites.py`. On construit **un** langage textuel typé, avec un vérificateur de types et un
aiguillage explicite vers le moteur compétent, sans modifier aucun moteur existant.

## Grammaire fixée

```text
ligne    := TYPE nom '=' appel | 'demande' appel | vide | commentaire '#'
appel    := IDENT '(' arguments? ')'
TYPE     := graphe | filtre | polygone | unites
littéral := entier | rationnel p/q | point (x,y) | arête a-b
```

Constructeurs et types produits :

```text
aretes(a-b, ...)                  -> Graphe       (n = plus grand sommet + 1)
poids(G, sommets(w,...), aretes(w,...)) -> Filtration   (une arête de G par poids)
points((x,y), ...)                -> Polygone     (normalisé en orientation positive, ≥ 3 points)
zn(n)                             -> GrapheUnites
```

Requêtes et types d'arguments :

```text
betti(G,k)            Graphe × Nat      -> Nat    β_k du graphe (1-dimensionnel)
drapeau_betti(G,k)    Graphe × Nat      -> Nat    β_k du complexe de drapeau
barres(F,k)           Filtration × Nat  -> Barres partie positive, degré k
aire(P)               Polygone          -> Q      aire signée, orientation positive
indice(P,(x,y))       Polygone × Point  -> Z      indice du point
squelette_betti(P,k)  Polygone × Nat    -> Nat    1-squelette du bord
rempli_betti(P,k)     Polygone × Nat    -> Nat    après remplissage en éventail
beta0(U) / beta1(U)   GrapheUnites      -> Nat    β₀ = τ(n), β₁ par rang
```

## Codes d'erreur fixés

```text
E01 nom inconnu          E05 littéral mal formé
E02 type d'argument      E06 type déclaré incompatible
E03 arité                E07 nom déjà défini
E04 commande inconnue    E08 degré négatif
```

## Format de sortie fixé

Entier pour `Nat` et `Z` ; `p/q` réduit (ou `n` si le dénominateur vaut 1) pour `Q` ;
`[(b,d), ...]` trié pour `Barres`, avec `inf` pour une classe infinie.

## Programmes fixés (22), sorties écrites avant exécution

| # | programme | sortie attendue |
|---|---|---|
| 1 | `graphe G = aretes(0-1,1-2,2-0)` puis `demande betti(G,1)` | `1` |
| 2 | idem, `demande betti(G,0)` | `1` |
| 3 | idem, `demande drapeau_betti(G,1)` | `0` |
| 4 | idem, `demande drapeau_betti(G,0)` | `1` |
| 5 | `aretes(0-1,1-2,2-3,3-0)` puis `demande betti(G,1)` | `1` |
| 6 | `aretes(0-1,1-2,2-3,3-0,0-2)` puis `demande drapeau_betti(G,1)` | `0` |
| 7 | carré de poids nuls, `demande barres(F,1)` | `[(0,inf)]` |
| 8 | carré + diagonale de poids 1, `demande barres(F,1)` | `[(0,1)]` |
| 9 | `aretes(0-1)`, `sommets(0,2)`, `aretes(0)`, `demande barres(F,0)` | `[(0,inf)]` |
| 10 | `points((0,0),(4,0),(0,3))`, `demande aire(P)` | `6` |
| 11 | idem, `demande indice(P,(1,1))` | `1` |
| 12 | idem, `demande indice(P,(4,4))` | `0` |
| 13 | idem, `demande squelette_betti(P,1)` | `1` |
| 14 | idem, `demande rempli_betti(P,1)` | `0` |
| 15 | `points((0,0),(1,0),(1,1),(0,1))`, `demande aire(P)` | `1` |
| 16 | idem, `demande indice(P,(1/2,1/2))` | `1` |
| 17 | idem, `demande rempli_betti(P,1)` | `0` |
| 18 | `zn(15)`, `demande beta0(U)` | `4` |
| 19 | idem, `demande beta1(U)` | `24` |
| 20 | `zn(199)`, `demande beta1(U)` | `19306` |
| 21 | `zn(2)`, `demande beta0(U)` | `2` |
| 22 | triangle, `demande drapeau_betti(G,2)` | `0` |

Le cas 9 est un piège volontaire : le sommet 1 naît à 2 et l'arête aussi, donc la classe
meurt à sa naissance et seule `(0,inf)` reste dans la partie positive.

## Programmes d'erreur fixés (8), codes écrits avant exécution

| # | programme | code |
|---|---|---|
| E1 | graphe puis `demande aire(G)` | `E02` |
| E2 | graphe puis `demande betti(G)` | `E03` |
| E3 | graphe puis `demande flou(G,1)` | `E04` |
| E4 | graphe puis `demande betti(X,1)` | `E01` |
| E5 | `polygone P = points((0,0),(1,1))` | `E05` |
| E6 | `graphe G = points((0,0),(1,0),(0,1))` | `E06` |
| E7 | deux fois `graphe G = aretes(0-1)` | `E07` |
| E8 | graphe puis `demande betti(G,-1)` | `E08` |

## Non-régression : le parseur contre les moteurs directs

- **64 graphes** étiquetés sur 4 sommets : `betti(G,0)`, `betti(G,1)`, `drapeau_betti(G,1)`
  comparés au calcul direct (parcours, formule cyclomatique, rang de `∂₂`). `3×64 = 192`.
- **516 triangles** de la grille `4×4` : `aire(P)`, `indice(P,(0,0))` et `rempli_betti(P,1)`
  comparés aux fonctions du cycle 08. `3×516 = 1 548`.
- **49 valeurs** `n = 2..50` : `beta0(U)`, `beta1(U)` comparés à `τ(n)` et au rang de la
  matrice d'incidence. `2×49 = 98`.

## Cible, commande, ressources

- Total : `22 + 8 + 192 + 1 548 + 98 = 1 868`. Cible **1 868/1 868**, 0 échec.
- Commande : `python RATISS-LABO-11/parseur.py`. CPU, < 120 s.
- Aucun moteur existant n'est modifié : le parseur les importe tels quels.
