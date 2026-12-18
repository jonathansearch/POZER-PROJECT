# Protocole v2 — cycle 10 : lot B reconstruit (le lot v1 était mal fondé)

## Ce que le premier lancement a montré

`RESULTATS-ECHEC-01.txt` : **4 884/4 914**, 30 échecs, tous sur `B*: centroïdes`.
Diagnostic exact, fait sur le premier cas fautif :

```text
quad  ((0,0), (0,1), (0,2), (1,0))     enveloppe = triangle (0,0),(1,0),(0,2)
poly  (0,0),(1,0),(0,1),(0,2)          le point (0,1) est SUR l'arête (0,0)-(0,2)
éventail : (0,0),(1,0),(0,1)  aire 1/2 ; (0,0),(0,1),(0,2)  aire 0
centroïde du triangle dégénéré = (0,1) : il est sur la courbe, l'indice n'y existe pas
```

Deux erreurs dans mon protocole v1 :

1. **`56` était faux.** Sur les `126` quadruplets de `{0,1,2}²`, `70` sont en position
   convexe, mais parmi les `56` autres, seuls **8** ont un point *strictement* intérieur ;
   les **48** restants ont un point **sur une arête** de l'enveloppe. Un tel polygone
   `(0,0),(1,0),(0,1),(0,2)` n'est pas simple au sens strict : son bord repasse par le
   sommet `(0,1)`.
2. **Mon argument « l'éventail d'un polygone simple pave en triangles d'aire positive »**
   est faux dès qu'il y a trois sommets consécutifs alignés : l'éventail contient alors un
   triangle d'aire nulle, dont le centroïde est **sur** la courbe.

Je ne corrige pas le contrôle pour le faire passer : je reconstruis le lot sur des objets
qui satisfont réellement les hypothèses.

## Lot B reconstruit — 516 quadrilatères « entaillés »

Pour chaque triangle `(h0,h1,h2)` orienté positivement de la grille `4×4` (les 516 du
cycle 08), soit `p` son centroïde, **strictement intérieur** par convexité. Le polygone

```text
P = (h0, h1, p, h2)
```

est simple, orienté positivement, et possède **exactement un sommet rentrant** (`p`).
Coordonnées rationnelles exactes, aucun cas dégénéré. `5` contrôles par cas :

1. `Aire^±(P) > 0` ;
2. exactement un sommet rentrant (`cross < 0`) ;
3. `Ind = 1` aux centroïdes des **deux** triangles de l'éventail (aires positives garanties) ;
4. `Ind = 0` en un point hors de la boîte englobante ;
5. `Ind` égale l'oracle de parité sur les points de la grille `4×4` hors courbe.

Soit `5 × 516 = 2 580`.

## Lots A et C (inchangés)

- **Lot A** : le saut certifié sur les 642 polygones convexes, `2` contrôles par arête,
  `1 996` arêtes → **3 992**.
- **Lot C** : trois algorithmes indépendants (rayon horizontal, rayon vertical, parité) sur
  les 642 convexes **et** les 516 entaillés → **1 158**.

## Cible corrigée, déclarée

- Total : `3 992 + 2 580 + 1 158 = 7 730`. Cible **7 730/7 730**, 0 échec.
- Commande : `python RATISS-LABO-10/saut_indice.py`. CPU, calcul exact, < 120 s.
- Le lot v1 et sa sortie d'échec restent dans le dossier : ils documentent l'erreur.
