# Protocole préfixé — cycle 08 : géométrie exacte, aire signée, remplissage, indice

## Question

Le langage sait dire `Aire`, `Polygone`, `Remplir`, `H₁`. Il ne sait pas encore relier un
objet **géométrique** (un polygone, son aire, son orientation) à un **invariant entier**
qui vive dans la même famille que `β_k`. On construit ici deux ponts exacts, sur des
rationnels, sans flottants :

1. **le pont de remplissage** : le bord d'un polygone simple est un cycle, donc
   `β₁=1` dans son 1-squelette ; une triangulation en éventail ajoute les diagonales et
   les faces, et fait tomber `β₁` à `0` avec `χ=1` ;
2. **le pont d'indice** : pour un point `x` hors de la courbe, l'indice
   `Ind_γ(x) ∈ ℤ` (nombre d'enroulement) est un invariant entier, additif sur la
   décomposition en triangles, et égal à `1` à l'intérieur / `0` à l'extérieur d'un
   polygone simple.

## Modèle et primitives fixées

- Points du plan à coordonnées **rationnelles** (`Fraction`), donc calcul exact.
- `Aire^±(P) = ½ Σ (x_i·y_{i+1} − x_{i+1}·y_i)`, signée, orientation trigonométrique positive.
- `Ind_γ(x)` : nombre d'enroulement, algorithme des croisements signés (comptage `±1`
  selon le côté de l'arête), exact sur les rationnels.
- Oracle **indépendant** pour « intérieur » : parité des croisements d'un rayon horizontal
  (valide pour un polygone simple). L'indice et la parité sont deux algorithmes distincts.
- `SurBord(γ,x)` : test exact (produit vectoriel nul **et** projection dans la boîte de
  l'arête). Un point du bord est **exclu** de la comparaison indice/parité et compté à part.
- `Remplir(P)` : éventail depuis le sommet `0`, qui ajoute `n−3` diagonales et `n−2` faces.
  Sans les diagonales, `χ` vaudrait `2` : c'est un contrôle que le remplissage est complet.
- `β_k` par rangs de `∂_1` et `∂_2` sur `F₂`, avec le module du cycle 07 réutilisé tel quel.

## Lot A — tous les triangles de la grille 4×4

Points `{0,1,2,3}²` (16 points), tous les `C(16,3) = 560` triples.
Prédiction : `44` triples alignés (16 horizontaux + 16 verticaux + 6 de pente `+1` +
6 de pente `−1`), donc **516** triangles non dégénérés.

Contrôles par triangle, `5 + 16 = 21` :
1. `Aire^±(ordre trigonométrique) > 0` et `Aire^±(ordre inverse) = −Aire^±(ordre direct)` ;
2. `Aire^±(P) = Σ_i Aire^±(T_i)` sur l'éventail, chaque terme positif ;
3. 1-squelette : `β₀ = 1` et `β₁ = 1` ;
4. rempli : `β₁ = 0` et `χ = 1` ;
5. additivité de l'indice : pour tout point de la grille hors de toute arête de l'éventail,
   `Ind_P(x) = Σ_i Ind_{T_i}(x)` ;
6. pour chacun des 16 points de la grille : si `SurBord` alors contrôle vrai, sinon
   `Ind_P(x) = 1` si parité impaire, `0` sinon.

## Lot D — tous les quadrilatères (enveloppes convexes) de la grille 3×3

Points `{0,1,2}²` (9 points), les `C(9,4) = 126` quadruplets ; on prend l'enveloppe
convexe exacte (monotone chain, sommets alignés retirés). Aucun quadruplet de `3×3`
n'est aligné, donc chaque enveloppe a au moins 3 sommets : 126 polygones valides.
Contrôles : les mêmes `5 + 9 = 14` (9 points de la grille `3×3`).

## Lot B — transformations exactes

Sur les **40 premiers** triangles non dégénérés du lot A :
- `R = [[3/5,−4/5],[4/5,3/5]]` (rotation rationnelle, déterminant 1) ;
- translation `t = (1/2, 7/3)` ;
- homothétie `λ = 3/2`.
Contrôles par triangle, `6` : `Aire^±` invariante par `R` ; invariante par translation ;
multipliée par `λ² = 9/4` par homothétie ; `Ind_{R·P}(R·x) = Ind_P(x)` sur les 16 points ;
`Ind_{P+t}(x+t) = Ind_P(x)` sur les 16 points ; `(β₀,β₁)` du squelette invariants.

## Lot C — indice à l'intérieur garanti

Centroïdes : pour chaque triangle du lot A (**516**) et chaque polygone du lot D
(**126**), un contrôle global : pour chaque triangle `T_i` de l'éventail,
`Ind_P(centre(T_i)) = 1`. Le centroïde d'un triangle est strictement intérieur à ce
triangle, et les triangles de l'éventail partitionnent `P` : le point est donc
strictement intérieur à `P`, sans ambiguïté de bord. Soit `516 + 126 = 642`.

## Cible, commande, ressources

- Total fixé : `10 836 + 1 764 + 240 + 642 = 13 482`. Cible **13 482/13 482**, 0 échec.
- Commande : `python RATISS-LABO-08/polygones.py`, CPU, calcul exact, < 120 s.
- Protocole et script hachés avant exécution. Les contrôles sont liés et les lots finis.
- Diagnostics hors bilan imprimés : nombre de triangles rejetés, nombre d'enveloppes à
  4 sommets, nombre de points de grille tombant sur un bord.

## Question suivante tirée du protocole

Le saut de l'indice à travers une arête (il vaut `±1` et c'est là que le cycle « compte »)
n'est pas testé ici : il demande un point extérieur garanti, donc un choix de `ε` contrôlé.
C'est la prochaine attaque, avec la somme des indices comme forme linéaire sur les chaînes.
