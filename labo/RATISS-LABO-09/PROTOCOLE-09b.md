# Protocole 09b — la décomposition de `Graphe^×_n` en graphes d'unités

## Question (celle laissée par le protocole 09)

Le protocole 09 a démontré `β₀(G^×_n) = τ(n)`. Il laisse une conjecture :

```text
H_m          graphe sur Unités(m), arêtes {x, u·x mod m} pour u ∈ Unités(m) ; H_1 = {0}
Classe_g(n) ≅ H_{n/g}     par x = g·x' ↦ x'
CONJECTURE   β₁(G^×_n) = Σ_{m | n} β₁(H_m)
```

Elle est censée être une conséquence de l'isomorphisme, pas une coïncidence : `β₁` est
additif sur les composantes connexes, et les composantes sont les `Classe_g(n)`.

## Lots fixés avant exécution

- **Lot A** : `n = 2..200` (199 valeurs). Un contrôle par `n` : l'égalité de `β₁(G^×_n)`
  et de `Σ_{m|n} β₁(H_m)`, avec `β₁` calculé par rang de la matrice d'incidence (et non
  par `E − V + c`).
- **Lot B** : `n = 2..200`. Un contrôle par `n`, global sur tous les diviseurs `g` de `n` :
  l'application `x ↦ x/g` envoie bijectivement `Classe_g(n)` sur les sommets de `H_{n/g}`
  et l'ensemble des arêtes sur celui de `H_{n/g}`.

Total fixé : `199 + 199 = 398`. Cible **398/398**, 0 échec.

Commande : `python RATISS-LABO-09/decomposition.py`, CPU, < 120 s.
