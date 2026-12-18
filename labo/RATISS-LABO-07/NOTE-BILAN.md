# Note de bilan — cycle 07

## Ce qui a été obtenu

- Moteur : `persistance_drapeau.py`, réduction standard des matrices de bord sur `F₂`
  sur une filtration de complexes de drapeau `K_t` (cliques de naissance ≤ t).
- Campagne finale : **3 611/3 611 contrôles réussis, 0 échec**, code de sortie 0
  (`RESULTATS.txt`).
- Lots : 7 cas fixés à la main, 64 graphes sur 4 sommets, 1 024 graphes sur 5 sommets.
- Diagnostic hors bilan : sur les 64 graphes du lot B, le remplissage des triangles tue
  **31** classes H₁ ; **23** graphes contiennent au moins un triangle. Le nombre de
  classes tuées dépasse donc le nombre de graphes à triangle : un graphe peut en perdre
  plusieurs.
- Cycle 07b (`PROTOCOLE-07b.md`, `RESULTATS-07b.txt`) : **300/300** cas stables quand on
  change l'ordre de départage des simplexes de même `(naissance, dimension)`.

## Trois erreurs d'instrument, conservées

1. `RESULTATS-ECHEC-01.txt` : premier lancement, **3 589/3 598**, 9 échecs.
   Deux causes réelles : le tri d'affichage, et surtout **deux attentes fausses de ma part**
   (`carré+diag1`, `pentagone+corde2`), analysées dans `PROTOCOLE-v2.md`. La machine avait
   raison dans les deux cas.
2. Bug de code : le simplexe vide `()` entrait dans l'énumération puis dans `max()`.
3. Bug de contrôle : `β₁` comparé à `len(simplices) − rang ∂₁ − rang ∂₂` au lieu de
   `n₁ − rang ∂₁ − rang ∂₂` (`len` comptait tous les degrés). Corrigé par `dim_count`.

## Erreur d'arithmétique de protocole, déclarée

Le protocole v2 annonçait `12` contrôles par cas, soit un total de `3 604`. Le code en
exécute `13` par cas : la comparaison finale des vecteurs `β₀,β₁` aux valeurs écrites à la
main est un contrôle supplémentaire, lié mais réel. Le total exact est donc
`7×13 + 7×64 + 3×1 024 = 91 + 448 + 3 072 = 3 611`. Le garde-fou du script a été corrigé
de 3 604 à 3 611 **après** constat, sans toucher à la liste des contrôles : c'est une
correction de comptabilité, pas un déplacement de cible.

## Quatrième erreur, corrigée par le calcul : ma règle sur les barres nulles

J'avais écrit dans `PROTOCOLE-v2.md` que « le nombre de barres `[b,b)` dépend de l'ordre de
départage ». Le cycle 07b réfute cette affirmation : sur 300 graphes pondérés et 5
départages aléatoires chacun, **aucune divergence**, ni sur le code-barres positif, ni sur
le nombre de barres nulles.

La raison est un argument de rang, pas une coïncidence :

```text
naissances_k(t) = #{k-simplexes nés à t} − (rang ∂_k(t) − rang ∂_k(t⁻))
morts_k(t)      = rang ∂_{k+1}(t) − rang ∂_{k+1}(t⁻)
```

Les deux quantités sont fixées par le complexe à chaque seuil, donc par la filtration. Le
code-barres complet, barres nulles comprises, est donc canonique. Ce qui reste vrai, et
qui est la vraie règle utile, est plus faible : **une barre `[b,b)` ne contribue à aucun
`β_k(t)`**, elle ne porte donc aucune information sur le module. On peut l'exclure pour
calculer sans rien perdre, à condition de le déclarer — ce que faisait déjà le cycle 06.

## Acquis de langage (à intégrer au Grand Livre)

```text
Drapeau(G)            complexe des cliques de G
Nais(σ)               max des poids des sommets et arêtes de σ
Persistance(K^•, F₂)  réduction → Barres_k
Barres_k^{>0}         barres utiles (d > b, ou d = ∞) : elles seules portent β_k(t)
Barres_k^{=0}         barres [b,b) : canoniques mais vides, jamais comptées dans β
β_k(t) = #{[b,d) ∈ Barres_k^{>0} : b ≤ t < d}
```

**Deux faits de calcul à retenir pour le langage :**
- une corde dans un pentagone ne tue pas la classe H₁, elle la déplace vers un 4-cycle ;
- il faut le remplissage complet (`K₄` → 3-simplex) pour que `β₁` tombe à zéro.

## Suite

`SousNiveauPondéré(G, w_V, w_E)` est maintenant calculable de bout en bout avec H₀ et H₁.
La question ouverte du protocole — écart exact entre lecture graphe et lecture drapeau —
est mesurée : cet écart vaut `rang(∂₂)`, donc il est nul exactement pour les graphes sans
triangle, et non nul dès qu'un triangle apparaît.
