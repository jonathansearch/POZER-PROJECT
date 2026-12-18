# Protocole — cycle 24 : le registre de compression de nos structures

## La question

Le cycle 23 a mesuré que le coût d'une recherche est la **taille de l'espace**, et que l'écart
entre cette taille et la **description** fait toute la différence. Question : **où sont nos
propres structures dans cet écart ?** Et la loi de compression explique-t-elle vraiment la
difficulté de `SAT` ?

## La mesure

Pour chaque structure, deux nombres, et un rapport :

```text
d      = longueur de la description, en bits   (convention explicite ci-dessous)
N      = nombre d'objets à parcourir
ρ = d / log₂ N          ρ → 0 : succinct      ρ = Θ(1) : constant      ρ → ∞ : explicite
```

**Convention pour `d`**, et elle est une convention : c'est la longueur de la description
**la plus courte que j'écris explicitement**, dans un modèle de coût fixé (un entier coûte
`⌈log₂⌉` bits, un couple d'entiers la somme). Les conclusions ne portent donc pas sur `d` mais
sur **les exposants** de `d(n)` et de `log₂N(n)`, qui sont exacts.

| structure | description `d(n)` | espace `N(n)` | coût mesuré |
|---|---|---|---|
| 1. chemin explicite | `n·⌈log₂(n+1)⌉` | `n` | `n−1` |
| 2. graphe des transferts | `n+1` (on écrit `N = 2ⁿ`) | `C(N+2,2)` | `N` |
| 3. grille `tⁿ`, `t = 4` | `⌈log₂(n+1)⌉ + 2` | `4ⁿ` | `n(t−1)` |
| 4. 3-SAT, `m = 4n` | `m·(3⌈log₂(n+1)⌉+3)` | `2ⁿ` | `2ⁿ` |
| 5. hamiltonien local (type t-J) | `8n` | `2ⁿ` | `2ⁿ` |
| 6. table de vérité | `2ⁿ` | `2ⁿ` | `2ⁿ` |

## Lots

- **A** (120) : la variation de `ρ` entre `n` et `n+1` a le signe prédit par le régime
  (croissant pour les explicites, décroissant pour les succincts), pour `n = 1..20`.
- **B** (120) : le coût mesuré est `≤ N` (l'espace) pour les six structures.

## Cible, commande

- Total : `240`. Cible **240/240**, 0 échec.
- Commande : `python RATISS-LABO-24/registre_compression.py`, CPU, < 60 s.

## Ce que le cycle doit trancher

Le point qui compte : **`SAT` est-il dans le régime comprimé ?** Si `ρ(SAT) → ∞`, alors la loi
de compression **n'explique pas** `SAT` — et ma synthèse du cycle 23 est à restreindre. Ce
serait une correction de mon propre travail, et c'est le but.
