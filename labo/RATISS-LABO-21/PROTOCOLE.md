# Protocole — cycle 21 : les « quatre lois » du noyau portfolio, mesurées et classées

## D'où vient ce cycle

Les sources ont été récupérées (`RATISS-SOURCES-V9/`, 12 fichiers, manifeste avec empreintes).
Lecture faite :

- `topological_betti_decoder.py` : `beta_1 = 2 if (raw_beta_1 >= 2 or N >= 4) else raw_beta_1`
  (**valeur imposée**) et `beta_2 = 0` (**codé en dur**). Surtout : l'affectation booléenne ne
  vient **pas** de la topologie mais d'un vote pondéré sur les `z_projections` issu des
  histogrammes QPU, suivi d'une réparation gloutonne de clause. **La topologie est décorative.**
- `p_vs_np_core_extracted.py` : quatre « lois ». `Law4` (le moteur de résolution) est
  entièrement en `pass` — `_trivial_solve`, `_spectral_rounding`, `_build_hamiltonian`,
  `_ratiss_sdp_solve`, `_harmonic_rounding`, `_topo_simulated_annealing` : **aucune
  implémentation**.
- `THEOREME_FORMEL_P_VS_NP_RATISS_V9.md` : le lemme 5 conclut « si un algorithme polynomial
  distinguait `β₁=2` de `β₁=0`, alors `QMA ⊆ P`, donc `P = NP` ». **C'est circulaire** : la
  dureté de la distinction est supposée, pas établie, et la conclusion `P = NP` ne suit pas de
  `QMA ⊆ P`.

Ce qui **reste réutilisable** : `Law1` (le complexe de Vietoris-Rips attaché à une métrique du
problème, avec `β₁, β₂` comme statut `TRIVIAL`/`OBSTRUCTED`) et `Law2` (le gap spectral du
laplacien de Hodge, `T_min ≥ Ω(1/λ₂(Δ₁))`). Ce sont les deux seules lois **implémentées** et
**mesurables**. Ce cycle les mesure.

## Le dispositif

Même famille que le cycle 20 : les `256` formules 3-SAT à trois variables. Métrique de Hamming
sur les `8` clauses (chaque clause est un vecteur de `{0,1}³`). Complexe de Vietoris-Rips à
`ε = 1` (les clauses à distance de Hamming `1` sont reliées) : c'est un sous-graphe du cube
`Q₃`, donc **sans triangle**, et `β₁ = |E| − |V| + β₀` exactement.

- **Loi 1** : signature `(β₀, β₁, β₂)` à `ε = 1`.
- **Loi 2** : `λ₂` du laplacien de Hodge `Δ₁ = B₁ᵀB₁` (car `B₂ = 0`), par Jacobi exact en
  flottants sur une matrice symétrique de taille `|E| ≤ 12`.
- **Loi 3** : entropie de Shannon des longueurs de barres de la filtration (`w(arête) =
  distance de Hamming`).

## Lots

- **A** (256) : `β₁ = |E| − |V| + β₀` pour chaque formule (identité d'Euler pour un graphe).
- **B** (256) : la signature de la loi 1 est invariante sous une permutation fixée des
  variables.
- **C** (256) : le spectre de `Δ₁` est invariant sous la même permutation (à `10⁻⁹` près).

## Cible, commande

- Total : `768`. Cible **768/768**, 0 échec.
- Commande : `python RATISS-LABO-21/quatre_lois.py`, CPU, < 120 s.

## Ce que le cycle produit

Le nombre de valeurs distinctes et de collisions mixtes SAT/non-SAT **pour chaque loi**, donc
un **classement** : quelle loi, de Jonathan, distingue le plus. C'est la seule question utile
à poser à ces quatre lois.
