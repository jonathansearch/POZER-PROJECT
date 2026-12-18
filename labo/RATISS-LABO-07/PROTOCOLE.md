# Protocole préfixé — cycle 07 : filtrations de complexes de drapeau et persistance H₀/H₁

## Question

Le Grand Livre signale (divergence n° 6) qu'un même dessin peut être un graphe de
dimension 1 ou un complexe où les triangles sont remplis, et que les nombres de Betti
diffèrent. Le cycle 06 ne calculait que H₀ sur des graphes. Ici on construit une
**filtration réelle de complexes de drapeau** et on calcule les barres H₀ et H₁ par
réduction matricielle sur `F₂`, puis on mesure l'écart entre la lecture « graphe » et
la lecture « drapeau » sur les mêmes données.

## Modèle fixé avant exécution

- Graphe simple `G=(V,E)` avec un poids entier par sommet `w_V` et un poids entier par
  arête `w_E`. Les poids sont ignorés pour la forme du complexe : ils ne fixent que les
  dates de naissance.
- Complexe de drapeau `Drapeau(G)` : un simplex est une clique de `G` ; toutes ses faces
  sont présentes.
- Naissance d'un simplex `σ` : `naissance(σ) = max(w_V(v) pour v∈σ, w_E(e) pour e⊂σ)`.
  Comme une face a toujours une naissance ≤ celle de son coface, la famille
  `K_t = {σ : naissance(σ) ≤ t}` est une filtration emboîtée.
- Barres : réduction standard des matrices de bord sur `F₂` après tri des simplexes par
  `(naissance, dimension, nom)`. Une colonne nulle donne une classe naissante ; une
  colonne non nulle de pivot `i` apparie le simplex `i` (mort) avec son coface (naissance).
  Les classes jamais appariées donnent une barre infinie `[b,∞)`.
- Une barre de longueur zéro `[b,b)` est **conservée** : le code-barres est un invariant
  de la filtration, pas une convention d'affichage. Elle n'est jamais active car
  `β_k(t) = #{barres [b,d) avec b ≤ t < d}`.
- Degrés calculés : 0, 1, 2, 3 (suffisant pour les graphes à ≤ 5 sommets ; `K₄` remplit
  le 3-simplex).

## Cas fixés à la main, avant exécution

Seuils de contrôle `t ∈ {0,1,2}`. Code-barres attendus, multiplicités explicites.

1. `carré` : `w_V=[0,0,0,0]`, arêtes `(0,1),(1,2),(2,3),(0,3)` de poids 0.
   H₀ = `[(0,∞), (0,0)×3]` ; H₁ = `[(0,∞)]` ; `β₀=[1,1,1]` ; `β₁=[1,1,1]`.
2. `carré+diag1` : idem plus `(0,2)` de poids 1.
   H₀ = `[(0,∞), (0,0)×3]` ; H₁ = `[(0,1)]` ; `β₀=[1,1,1]` ; `β₁=[1,0,0]`.
3. `pentagone+corde2` : 5-cycle de poids 0, plus `(0,2)` de poids 2.
   H₀ = `[(0,∞), (0,0)×4]` ; H₁ = `[(0,2)]` ; `β₀=[1,1,1]` ; `β₁=[1,1,0]`.
4. `deux carrés reliés` : carrés `0-1-2-3` et `4-5-6-7`, chemin `(3,4)`, tout de poids 0.
   H₀ = `[(0,∞), (0,0)×7]` ; H₁ = `[(0,∞), (0,∞)]` ; `β₀=[1,1,1]` ; `β₁=[2,2,2]`.
5. `triangle` : `w_V=[0,0,0]`, arêtes `(0,1),(1,2),(0,2)` de poids 0. Le drapeau remplit
   la face : H₀ = `[(0,∞), (0,0)×2]` ; H₁ = `[(0,0)]` ; `β₀=[1,1,1]` ; `β₁=[0,0,0]`.
6. `K4` : 4 sommets de poids 0, 6 arêtes de poids 0. Le drapeau est le 3-simplex plein :
   H₀ = `[(0,∞), (0,0)×3]` ; H₁ = `[(0,0)×3]` ; `β₀=[1,1,1]` ; `β₁=[0,0,0]` ;
   `χ=1` aux trois seuils.

## Lots systématiques

- **Lot B** : les **64** graphes simples étiquetés sur 4 sommets, `w_V=0`, chaque arête
  présente de poids 1. Contrôles par graphe : `β₀(0)=4` ; `β₁(0)=0` ; `β₀(1)` des barres
  contre un parcours BFS indépendant ; `β₁(1)` des barres contre
  `m − n + c − rang(∂₂)` calculé par élimination séparée ; identité d'Euler ;
  `∂∘∂=0` sur le complexe actif ; invariance de `(β₀,β₁)` sous une permutation fixée
  des étiquettes. Soit `7×64 = 448` contrôles.
- **Lot C** : les **1 024** graphes simples étiquetés sur 5 sommets, tous poids 0.
  Contrôles : `β₀` contre BFS ; `β₁` contre `m − n + c − rang(∂₂)` ; identité d'Euler.
  Soit `3×1 024 = 3 072` contrôles.

## Cible, commande, ressources

- Total fixé : `66 + 448 + 3 072 = 3 586` contrôles. Cible **3 586/3 586**, 0 échec, calcul exact.
- Commande : `python RATISS-LABO-07/persistance_drapeau.py` ; Python standard, CPU, < 120 s.
- Protocole et script hachés avant exécution ; sortie conservée telle quelle.
- Ces contrôles sont liés entre eux (plusieurs contrôles par objet) et le lot est fini :
  ils ne constituent pas 3 586 théorèmes indépendants. Aucun dépôt GitHub modifié.

## Question suivante tirée du protocole

Une fois la chaîne drapeau validée, mesurer sur le lot B l'écart
`β₁(graphe) − β₁(drapeau) = rang(∂₂)`, c'est-à-dire le nombre de classes tuées par le
remplissage des triangles, et vérifier qu'il est nul exactement quand le graphe est
sans triangle.
