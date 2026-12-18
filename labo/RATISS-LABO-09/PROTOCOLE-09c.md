# Protocole 09c — une formule close pour `β₁(Graphe^×_n)`

## Observation qui vient du cycle 09b

Les tables du cycle 09b montrent `H_9` avec `φ(9)=6` sommets et `15 = C(6,2)` arêtes,
`H_15` avec `8` sommets et `28 = C(8,2)` arêtes. Ce n'est pas un hasard :

**Énoncé 3 `[DÉMONSTRATION]` — `H_m` est le graphe complet `K_{φ(m)}`.**

Pour `x, y ∈ Unités(m)`, l'élément `u ≡ y·x^{-1} (mod m)` est inversible, donc
`{x,y}` est une arête de `H_m`. Toutes les paires sont des arêtes.

**Corollaire `[DÉMONSTRATION]` — formule close.**

```text
β₁(H_m) = C(φ(m),2) − φ(m) + 1 = (φ(m)−1)(φ(m)−2)/2
β₁(Graphe^×_n) = Σ_{m | n} (φ(m)−1)(φ(m)−2)/2
β₀(Graphe^×_n) = τ(n)
```

Le corollaire vient de la décomposition `Classe_g(n) ≅ H_{n/g}` (cycle 09b) et de
l'additivité de `β₁` sur les composantes.

## Lots fixés avant exécution

- **Lot A** : `m = 1..200`. Un contrôle par `m` : `H_m` a `φ(m)` sommets, `C(φ(m),2)`
  arêtes, et `β₁ = (φ(m)−1)(φ(m)−2)/2` (avec `H_1` = un sommet).
- **Lot B** : `n = 2..200`. Un contrôle par `n` : `β₁(G^×_n) = Σ_{m|n} (φ(m)−1)(φ(m)−2)/2`,
  le membre de gauche étant calculé par rang de la matrice d'incidence.

Total fixé : `200 + 199 = 399`. Cible **399/399**, 0 échec.
Commande : `python RATISS-LABO-09/formule_close.py`, CPU, < 120 s.
