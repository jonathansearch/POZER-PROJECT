# Protocole — cycle 16 : les trois régimes du pont (linéaire, polynomial, logarithmique)

## La découverte qui motive le cycle

Le cycle 13 a établi : arbre de décision linéaire décidant `S ⊆ ℝⁿ` de `W` composantes
`⇒` profondeur `k ≥ log₂ W`. **C'est vrai, mais ce n'est pas la borne la plus forte.**

Les feuilles d'un arbre de profondeur `k` ne sont pas `2^k` cellules quelconques : ce sont les
cellules d'un **arrangement d'au plus `k` hyperplans**. Or un arrangement de `m` hyperplans
dans `ℝⁿ` a au plus `Σ_{i=0}^{n} C(m,i)` cellules (Cover). D'où

```text
W ≤ min( 2^k , Σ_{i=0}^{n} C(k,i) )
```

Et cette seconde borne **domine la première dès que `k > n`**. Conséquences :

- `n = 1` : `W ≤ k+1`, donc `k ≥ W − 1`. **La borne est LINÉAIRE en `W`.**
- `n` fixé : `Σ_{i≤n}C(k,i) ~ k^n/n!`, donc `k ≥ (n!·W)^{1/n}`. **Polynomiale.**
- `n` qui croît avec `k` : on retombe sur `k ≥ log₂ W`. **Logarithmique.**

Il y a donc une **transition de régime** : linéaire → polynomial → logarithmique. Le pont
s'affaiblit quand la dimension augmente. **Et un circuit, c'est la limite de dimension
infinie** : c'est exactement pour cela que le mur est là. C'est la première explication
structurelle du mur que ce registre puisse offrir.

## Lots fixés

### Lot A — la borne d'arrangement (140 contrôles)

Pour `n = 1..10` et `k = 1..14` : `Σ_{i=0}^{n} C(k,i) = 2^k` si `k ≤ n`, et strictement
moins si `k > n`. C'est l'identité binomiale exacte, et c'est elle qui dit **quand** la
seconde borne mord.

### Lot B — le régime linéaire en dimension 1 (22 contrôles)

- **B1** : pour `W = 2..12`, un arbre linéaire de profondeur `W−1` décide `S = {0,2,4,…,2W−2}`
  (on construit l'arbre et on simule la classification). `11` contrôles.
- **B2** : aucune profondeur `< W−1` ne suffit : `k+1 < W` feuilles possibles. `11` contrôles.

### Lot C — le régime algébrique en dimension 1 (80 contrôles)

Nouveau moteur : **décomposition cellulaire exacte** d'un ensemble semi-algébrique de `ℝ`
(`S = {x : p_1(x) > 0 ∧ … ∧ p_k(x) > 0}`), par suite de Sturm sur `ℚ` et points d'échantillon
rationnels exacts. Théorème : `W ≤ kd + 1` (au plus `kd` racines, donc `kd+1` cellules).
Pour `d = 1..4`, `k = 1..4`, `5` familles de polynômes : `W ≤ kd+1`. `80` contrôles.

## Cible, commande

- Total : `140 + 22 + 80 = 242`. Cible **242/242**, 0 échec, calcul exact.
- Commande : `python RATISS-LABO-16/regimes.py`, CPU, < 120 s.
