# FICHE — Le pont est mort

**RATISS Labs · cycle 41 · 16 décembre 2026**

---

## 1. Le théorème négatif

> **Théorème.** Pour tout `k ≥ 4` et tout `N`, il existe `n` et un arbre de décision linéaire à `k`
> feuilles dont l'ensemble accepté a **au moins `N` composantes**.
>
> **Corollaire.** Aucune borne de la forme `W ≤ f(k)` ne peut tenir.

**Preuve, en trois lignes.**

L'arbre de profondeur `2` suivant a **`k = 4` feuilles** :

```text
si  somme(x) ≤ 2 :
    si  −somme(x) ≤ −2 :   → 1        (c'est-à-dire somme(x) = 2)
    sinon :                → 0
sinon :                    → 0
```

Il accepte `S = {x ∈ {0,1}ⁿ : somme(x) = 2}`.

Or deux points de **même poids** sont à distance **paire** — donc **jamais voisins**. Chaque point
est donc sa propre composante :

```text
W = |S| = C(n, 2)
```

`C(n,2)` **n'est pas borné** quand `n` grandit, à `k = 4` fixé. ∎

## 2. La table, et elle est sans appel

| `n` | `\|S\| = C(n,2)` | `W` | `2^k` (`k=4`) | le pont ? |
|---|---|---|---|---|
| 4 | 6 | 6 | 16 | tient |
| 5 | 10 | 10 | 16 | tient |
| 6 | 15 | 15 | 16 | tient |
| **7** | **21** | **21** | **16** | **FAUX** |
| 8 | 28 | 28 | 16 | **FAUX** |
| 9 | 36 | 36 | 16 | **FAUX** |
| 12 | 66 | 66 | 16 | **FAUX** |

**Le pont tombe à `n = 7`.** Et il ne peut pas être réparé : aucune fonction de `k` ne majore `W`.

## 3. Ce que ça détruit

Le pont était **l'objet central du programme** :

| cycle | ce qui tombe |
|---|---|
| 13 | `W ≤ 2^k` — **le pont lui-même** |
| 14 | la vision rotationnelle adossée au pont |
| 16 | les « trois régimes » (linéaire / polynomial / logarithmique) |
| 17 | « le pont est serré » — la grille n'était serrée que dans un régime qui n'existe pas |
| 18 | le facteur `e` |
| 36-38 | la version forte `W ≤ k`, déjà réfutée |
| 41 | **la version d'origine** |

**Neuf campagnes** reposaient sur cet objet. Elles tombent ensemble.

## 4. Pourquoi je ne l'avais pas vu pendant neuf campagnes

Parce que j'ai testé des **arbres aléatoires**. Un arbre aléatoire ne construit presque jamais
`{somme = 2}` : il faudrait tirer `(1,1,…,1)` puis `(−1,−1,…,−1)`, soit une probabilité
astronomique.

**Il fallait construire, pas tirer.**

> **Le hasard ne trouve pas les contre-exemples structurés.** C'est la leçon la plus chère du
> programme : `45 600` arbres aléatoires n'ont pas vu ce qu'un arbre écrit à la main donne en trois
> lignes.

## 5. Ce qui reste debout

| objet | statut |
|---|---|
| le lemme de comptage (`C` valeurs ≠ `2ⁿ` instances) | **`[DÉMONTRÉ]`** — intact |
| la contractilité du complexe quasi plein | **`[DÉMONTRÉ]`** — intact |
| le lemme du demi-espace | **`[CONJECTURE]`** — intact, et il n'a plus de rôle |
| le registre de compression (`ρ`) | **`[CALCULÉ]`** — intact |
| la parité et le coût | **`[CALCULÉ]`** — intact |
| **les deux bords** | **`[CALCULÉ]`** — intact, deux protocoles |
| le catalogue et l'absence de grain | **`[CALCULÉ]`** — intact |
| **le pont** | **`[RÉFUTÉ]`** |

## 6. La phrase

> **Le programme a passé neuf campagnes à construire un pont. Le pont n'existe pas : on peut avoir
> `C(n,2)` vallées avec quatre feuilles. Et c'est le programme lui-même qui l'a démoli — pas un
> contradicteur, pas une relecture : une construction de trois lignes, trouvée en cherchant ce que
> le hasard ne trouve pas.**

**Ce n'est pas un échec de la méthode. C'est la méthode.**
