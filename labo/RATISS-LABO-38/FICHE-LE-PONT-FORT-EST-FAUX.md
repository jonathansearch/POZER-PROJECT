# FICHE — Le pont fort est FAUX, et le pont du cycle 13 survit

**RATISS Labs · cycle 38 · 16 décembre 2026**

---

## 1. Le contre-exemple, écrit à la main

**La cellule acceptée.**

```text
A·x ≥ 2   avec A = (2, 2, −1, −2, −2, 2)
B·x ≥ 0   avec B = (0, −2, 2, 1, 2, −1)
```

**Les neuf points du cube qu'elle contient.**

| point | `A·x` | `B·x` |
|---|---|---|
| `100000` | 2 | 0 |
| `100011` | 2 | 1 |
| `100101` | 2 | 0 |
| `101001` | 3 | 1 |
| `110010` | 2 | 0 |
| `110111` | 2 | 0 |
| `111000` | 3 | 0 |
| `111011` | 3 | 1 |
| `111101` | 3 | 0 |

**Les 55 autres points du cube sont dehors** (vérifié un par un).

**Les distances.** Entre deux de ces neuf points : `2` ou `4`. **Jamais `1`.**

> **Donc aucun n'est voisin d'un autre : `W = 9` composantes isolées.**

## 2. L'arbre, et sa taille

```text
si (2,2,−1,−2,−2,2)·x ≤ 1 :  → 0  (deux feuilles, toutes deux 0)
sinon :
   si (0,−2,2,1,2,−1)·x ≤ −1 :  → 0
   sinon :                      → 1
```

**`k = 4` feuilles.** Et l'ensemble accepté a **`W = 9` composantes**.

> **`W = 9 > k = 4` → l'énoncé `W ≤ k` est FAUX.**

## 3. Ce qui survit, et c'est l'essentiel

```text
W = 9  ≤  2^4 = 16
```

> **L'énoncé du cycle 13 — `W ≤ 2^k` — SURVIT.**

C'était l'énoncé d'origine. La « version forte » que j'avais proposée au cycle 36 était une
**sur-enchère fausse**, et elle tombe.

## 4. Pourquoi je ne l'avais pas vue au cycle 36

Au cycle 36, j'ai testé **2 400** arbres avec des coefficients tirés uniformément dans `[−3,3]`. Le
cycle 38 en a testé **43 200** avec des hyperplans **structurés** (différences de deux points,
sommes de trois) — et c'est là qu'on trouve des feuilles **déconnectées**.

**La leçon de méthode.** 2 400 cas ne suffisaient pas. Ce n'est pas la première fois : c'est
exactement le mode d'échec du cycle 21 (population dégénérée). **Une conjecture non réfutée n'est
pas une conjecture vérifiée.**

## 5. Le statut, corrigé

| énoncé | statut |
|---|---|
| `W ≤ k` (version forte, cycle 36) | **`[RÉFUTÉ]`** — contre-exemple `W=9, k=4` |
| `W ≤ 2^k` (version du cycle 13) | **`[CONJECTURE]`** — 45 600 arbres, zéro contre-exemple |
| le lemme « convexe ⇒ connexe » | **`[RÉFUTÉ]`** — `{\|x−y\| ≤ 0,5}` donne `(0,0)` et `(1,1)` |
| le lemme « demi-espace ⇒ connexe » | **`[CONJECTURE]`** — 17 686 vérifications |

**Le trou du pont n'est donc pas le franchissement.** C'est : *pourquoi une feuille déconnectée ne
fait-elle pas déborder `W` au-delà de `2^k` ?* C'est une **autre** question, et elle est plus
intéressante.
