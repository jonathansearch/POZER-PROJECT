# Protocole préfixé — cycle 12 : β₂ non nul, Euler complet, et le piège du paramétrage

## Trois questions

1. Les cycles 07 et 08 n'ont jamais vu de `β₂ ≠ 0` : leurs complexes étaient des graphes ou
   des disques. Peut-on produire et contrôler une vraie classe de dimension 2, et même la
   faire **naître** dans une filtration ?
2. L'identité d'Euler n'a été testée que jusqu'à `β₁`. Que vaut-elle avec `β₂` et `β₃` ?
3. Le Grand Livre demande (partie IX, § 9) de « conserver à côté du nombre : domaine, objet,
   algorithme, version, unité et formule ». `L₁^max` est-il un invariant, ou dépend-il du
   **paramétrage** de la filtration ? C'est la question `P_sig`.

## Lot A — grilles `P_m □ P_n`, `2 ≤ m,n ≤ 5` (16 cas)

Le graphe grille est biparti, donc sans triangle : son complexe de drapeau est le graphe
lui-même. Prédiction : `β₁ = (m−1)(n−1)` (une classe par case unité, et
`E − V + 1 = mn − m − n + 1`), `β₂ = 0`.

Contrôles par cas (4) : `β₁` par rang égale `(m−1)(n−1)` ; `β₂ = 0` par rang ; `β₁` des
barres égale `β₁` du rang ; identité d'Euler par comptage contre Euler par Betti.
Soit `4×16 = 64`.

## Lot B — graphes multipartis complets, 5 et 6 sommets (15 cas)

Toutes les partitions de `5` et de `6` en **au plus 4 parts** (une part par sommet d'une
clique maximale ; au-delà, le complexe dépasserait la dimension 3 et le moteur du cycle 07,
qui ne rend que les degrés 0 à 3, serait dépassé — on ne le modifie pas).
Partitions retenues : `5` → `(5),(4,1),(3,2),(3,1,1),(2,2,1),(2,1,1,1)` ; `6` →
`(6),(5,1),(4,2),(4,1,1),(3,3),(3,2,1),(3,1,1,1),(2,2,2),(2,2,1,1)`. Soit **15** cas.

Contrôles par cas (4) : `β_k` des barres égale `β_k` du rang pour `k = 0,1,2,3` ; identité
d'Euler complète ; `∂∂ = 0` ; invariance du vecteur `β` sous une permutation fixée.
Soit `4×15 = 60`. Plus **2** contrôles explicites sur l'octaèdre `K_{2,2,2}` : `β₂ = 1`
(sa surface est `S²`) et `β₁ = 0`. Soit `62`.

## Lot C — naissance d'une classe H₂ (4 contrôles)

`K_{2,2,2}` privé de l'arête `(0,2)`, puis cette arête rendue au seuil `1`. Prédiction :
le complexe privé de deux triangles est un **disque** (`β₂ = 0`, `β₁ = 0`), et au seuil 1
la sphère se referme : `β₂ = 1` et une barre H₂ `[(1,∞)]`.

Contrôles : `β₂(0) = 0` ; `β₂(1) = 1` ; barres H₂ positives `= [(1,∞)]` ; `β₁(0) = β₁(1) = 0`.

## Lot D — retour à `P_sig` : le paramétrage compte (126 cas)

Pour chacun des **126** quadruplets de `{0,1,2}²` (ceux du cycle 08), on construit la
filtration de Vietoris–Rips **exacte** : arête `{i,j}` de poids `d²(i,j)`, entier. Les
barres H₁ sont donc exprimées en **distance au carré**, et non en distance.

Contrôles par cas (4) :
1. invariance des barres sous une permutation fixée des points ;
2. invariance sous translation par `(7,−5)` ;
3. homothétie de rapport `2` : les barres sont exactement multipliées par `4` ;
4. `β₁` des barres égale `β₁` du rang du complexe actif, à chaque seuil des barres.

Soit `4×126 = 504`.

**Diagnostic hors bilan, la vraie leçon :** on calcule
`L^{d²}_max = max_j (d_j − b_j)` (unités au carré) et
`L^dist_max = max_j (√d_j − √b_j)` (unités de distance), le second par **arithmétique
d'intervalle rationnelle exacte** sur les racines (bissection `isqrt`, largeur `2⁻⁶⁰`
doublée jusqu'à décision stricte). On compte les cas où l'**argmax change** : c'est la
preuve que `L₁^max` n'est pas un invariant du nuage, mais du couple (nuage, paramétrage).

## Cible, commande, ressources

- Total fixé : `64 + 62 + 4 + 504 = 634`. Cible **634/634**, 0 échec, calcul exact.
- Commande : `python RATISS-LABO-12/betti2_et_parametrage.py`, CPU, < 120 s.
- Aucun moteur existant n'est modifié.
