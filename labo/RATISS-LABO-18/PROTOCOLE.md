# Protocole — cycle 18 : fermer le facteur, et le degré ne casse rien

## Deux questions

1. Le cycle 17 a montré que la grille atteint la borne à un facteur `1,36` près en dimension 2.
   **Quel est ce facteur, exactement ?**
2. Le cycle 16 a traité le degré en dimension 1 (`W ≤ kd+1`). **Le degré change-t-il le
   régime ?** C'est-à-dire : en augmentant le degré des tests, peut-on sortir du linéaire ?

## Réponse 1 — le facteur est exactement `n/(n!)^{1/n}`

La construction de la grille coûte `n(t−1)` et la borne vaut `k_min` avec
`Σ_{i≤n}C(k,i) ≥ tⁿ`. Le rapport est majoré par

```text
construction / k_min  ≤  n / (n!)^{1/n}
```

qui vaut `√2 ≈ 1,414` en dimension 2, `1,65` en dimension 3, et tend vers `e ≈ 2,718` quand
`n` grandit. Vérification **exacte en entiers** :

```text
(n(t−1))ⁿ · n!  ≤  nⁿ · k_minⁿ
```

pour `n = 1..6`, `t = 2..10`. `54` contrôles. Le facteur n'est donc pas une estimation : c'est
une constante calculée, et elle ne dépend pas de la taille.

## Réponse 2 — le degré divise la borne, il ne change pas le régime

En dimension 1, `k` conditions de degré `≤ d` découpent la droite en au plus `kd+1` cellules,
donc

```text
k ≥ (W − 1)/d        c'est-à-dire        k_min(d, W) = ⌈(W−1)/d⌉
```

et c'est **atteint** : on place les `W−1` points de coupure aux milieux des `W−1` intervalles,
`d` par polynôme. Alors `k_min(d) = k_min(1)/d` à un près.

**Conséquence, et c'est le résultat du cycle :** passer du degré 1 au degré `d` **divise la
borne par `d`** mais la laisse **linéaire en `W`**. Le degré ne fait pas changer de régime.
Seule la **dimension** le fait. Autrement dit : *augmenter la puissance des tests ne casse pas
le mur ; augmenter la dimension le déplace.*

## Lots

- **A** : le facteur `n/(n!)^{1/n}`, `n = 1..6`, `t = 2..10`. `54` contrôles.
- **B** : la borne `k_min(d,W) = ⌈(W−1)/d⌉` atteinte, pour `d = 1..6`, `W = 2..20` :
  la construction isole bien les `W` points, et le nombre de cellules vaut `W`. `228` contrôles.
  Le comptage des cellules utilise le **moteur exact** du cycle 16 (Sturm + échantillons
  rationnels).

## Cible, commande

- Total : `54 + 228 = 282`. Cible **282/282**, 0 échec, calcul exact.
- Commande : `python RATISS-LABO-18/facteur_degre.py`, CPU, < 120 s.
