# Protocole — cycle 32 : prédiction annoncée d'avance, et grappes en grand

## Règle du cycle : la prédiction est écrite AVANT la mesure

Le cycle 31 a montré le danger : choisir le critère après avoir vu les données. Ici, **les deux
prédictions sont écrites avant toute exécution**, avec leur signe.

### Prédiction P1 — `λ₂` (connectivité algébrique)

> **Plus la couche est connectée, plus elle est facile.** Donc `λ₂` corrèle **négativement** avec
> le temps de relaxation.

Raison physique : une couche bien connectée se mélange vite ; les couches dures ont des
**goulots** (bottlenecks), donc un `λ₂` petit.

**Critère de réussite, annoncé d'avance :** accord de signe **négatif** avec les **deux**
thermomètres dans au moins **2/3** des cellules, **et cela dans les deux graines**.

### Prédiction P2 — grappes en grand

> **Plus l'espace des solutions est morcelé, plus la couche est dure.** Donc le nombre de grappes
> corrèle **positivement** avec le temps de relaxation, **et cela tient à `n = 16..20`**.

**Critère :** accord **positif** avec les deux thermomètres dans au moins **2/3** des cellules,
**dans les deux graines**.

## Le dispositif

- **Partie A** (`λ₂`) : `n = 10..14`, `δ ∈ {2,5 ; 3,0 ; 3,5}`, `8` couches, toutes les solutions
  énumérées, graines `20261216` et `424242`.
- **Partie B** (grappes) : `n = 16..20`, `δ ∈ {2,5 ; 3,0}`, `6` couches, jusqu'à `5 000`
  solutions énumérées (grappes calculées par union-find sur les voisins de Hamming 1, coût
  linéaire), graines `20261216` et `424242`.

## Lots

- **A1** : `0 ≤ λ₂ ≤ n` pour chaque couche.
- **A2** : `λ₂` invariant sous permutation des points.
- **B1** : `1 ≤ grappes ≤ nombre de solutions`.
- **B2** : grappes invariantes sous permutation des points.

## Cible, commande

- Commande : `python RATISS-LABO-32/lambda2_et_grappes.py`, CPU, < 280 s.

## Ce que le cycle tranche

Deux prédictions, écrites avant, testées deux fois. **Si l'une tombe, elle tombe** — et le
programme aura un survivant confirmé, ou un candidat de moins.
