# Protocole préfixé — cycle 09 : unités de `Z/nZ`, graphe multiplicatif, `β₀ = τ(n)`

## Question

Jusqu'ici la topologie du langage mangeait des graphes donnés. Peut-on lui donner un
graphe **produit par l'arithmétique** et obtenir un théorème, pas seulement un comptage ?
Candidat : le graphe des orbites de la multiplication par les unités modulo `n`.

## Objets fixés

```text
Unités(n)      = {u : 1 ≤ u < n, pgcd(u,n) = 1}
Graphe^×_n     sommets Z/nZ ; arêtes {x, u·x mod n} pour tout x et tout u ∈ Unités(n) ;
               arêtes simples, boucles supprimées
τ(n)           nombre de diviseurs positifs de n
Classe_g(n)    = {x : pgcd(x,n) = g}, pour g diviseur de n ; pgcd(0,n) = n
```

## Deux énoncés, démontrés avant de calculer

**Énoncé 1 `[DÉMONSTRATION]` — `β₀(Graphe^×_n) = τ(n)`.**

- *Invariance.* Si `u` est inversible modulo `n` et `y ≡ u·x (mod n)`, alors
  `pgcd(y,n) = pgcd(x,n)` : une arête ne sort jamais de sa classe `Classe_g(n)`.
- *Transitivité.* Soit `pgcd(x,n) = pgcd(y,n) = g`, `x = g·x'`, `y = g·y'`, `n = g·n'`,
  avec `pgcd(x',n') = pgcd(y',n') = 1`. Posons `u ≡ y'·(x')^{-1} (mod n')` et
  `u ≡ 1 (mod p^{a_p})` pour chaque premier `p` divisant `g` (théorème chinois). Alors
  `pgcd(u,n) = 1` et `u·x − y = g·(u·x' − y') ≡ 0 (mod g·n')`, donc `u·x ≡ y (mod n)`.
- Chaque `Classe_g(n)` est donc une seule orbite, et il y a exactement `τ(n)` classes.

**Énoncé 2 `[DÉMONSTRATION]` — pour `p` premier, `β₁(Graphe^×_p) = (p−2)(p−3)/2`.**

- `0` est isolé (toute arête `{0, u·0}` est une boucle supprimée) ;
- pour `x,y ≠ 0`, `u = y·x^{-1} mod p` est une unité, donc `{x,y}` est une arête : le
  sous-graphe non nul est `K_{p−1}` ;
- un graphe à `V` sommets et `c` composantes vérifie `β₁ = E − V + c`, soit
  `C(p−1,2) − p + 2 = (p−2)(p−3)/2`.

Ces deux énoncés sont écrits **avant** tout calcul ; les lots ne font que les éprouver.

## Lots fixés

- **Lot A** : `n = 2..200`, soit `199` valeurs. Contrôles par `n` :
  1. `β₀` par parcours en largeur `= τ(n)` ;
  2. l'ensemble des composantes **est exactement** l'ensemble des `Classe_g(n)` ;
  3. `β₁ = E − V + β₀` (identité cyclomatique, indépendante du parcours) ;
  4. l'application `x ↦ u·x` pour la plus grande unité `u` est un automorphisme
     (l'ensemble des arêtes est invariant).
  Soit `4 × 199 = 796`.
- **Lot B** : les `46` nombres premiers `p ≤ 200`. Contrôle : `β₁ = (p−2)(p−3)/2`.
  Soit `46`.
- **Lot C** : les `80` couples `2 ≤ a < b`, `pgcd(a,b)=1`, `a·b ≤ 100`.
  Contrôle : `β₀(Graphe^×_{ab}) = β₀(Graphe^×_a) · β₀(Graphe^×_b)`, c'est-à-dire la
  multiplicativité du pont. Soit `80`.
- **Lot D** : `n = 15`, tous les couples `(x,y)` de `Z/15Z` (`225`). Contrôles :
  la réduction modulo 3 et modulo 5 est un morphisme pour l'addition et pour la
  multiplication. Soit `2 × 225 = 450`.

## Cible, commande, ressources

- Total fixé : `796 + 46 + 80 + 450 = 1 372`. Cible **1 372/1 372**, 0 échec.
- Commande : `python RATISS-LABO-09/unites.py`, CPU, arithmétique entière exacte, < 120 s.
- Protocole et script hachés avant exécution. Les contrôles sont liés et les lots finis :
  ils éprouvent les deux énoncés, ils ne les remplacent pas.

## Question suivante tirée du protocole

`β₁` de `Graphe^×_n` pour `n` composé n'a pas de forme close évidente, mais la preuve de
l'énoncé 1 donne la décomposition. Posons

```text
H_m   graphe sur Unités(m), arêtes {x, u·x mod m} pour u ∈ Unités(m)
      (m = 1 : un seul sommet, β₁ = 0)
```

Alors l'application `x = g·x' ↦ x'` est un isomorphisme `Classe_g(n) ≅ H_{n/g}`, d'où la
conjecture `β₁(G^×_n) = Σ_{m|n} β₁(H_m)`. C'est la prochaine campagne : elle teste une
formule de décomposition, pas une simple valeur.
