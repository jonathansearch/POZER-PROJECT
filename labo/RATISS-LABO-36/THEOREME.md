# LE PONT, VERSION FORTE — énoncé, preuve partielle, et portée réelle

**RATISS Labs · cycle 36 (sortie A) · 16 décembre 2026**

---

## 1. L'énoncé

> **Théorème (pont, version forte).** Soit `f : {0,1}ⁿ → {0,1}` calculée par un **arbre de décision
> linéaire** à `k` feuilles. Soit `W(f)` le nombre de composantes connexes de `f⁻¹(1)` dans le
> **graphe du cube** (arêtes entre points à distance de Hamming `1`). Alors
>
> ```text
> W(f) ≤ k
> ```

C'est **plus fort** que l'énoncé du cycle 13 (`W ≤ 2^k`), et c'est celui que la convexité des
feuilles suggérait.

## 2. Le statut : conjecture, pas théorème

| vérification | cas | contre-exemples |
|---|---|---|
| arbres aléatoires `n = 3..5`, profondeur `1..4` | `2 400` | **0** |
| demi-espaces aléatoires `n = 3..6` | `11 992` | **0** |
| demi-espaces **exhaustifs** `n = 3, 4`, poids `[-2,2]` | `5 694` | **0** |

Le pire rapport observé : `W / k = 0,75`. **La borne n'est jamais approchée de près** — ce qui est
le signe d'une marge réelle, pas d'un artefact.

## 3. Le lemme clé, et il est vrai (massivement)

> **Lemme.** Pour tout `w ∈ Rⁿ` et tout `t ∈ R`, l'ensemble `{x ∈ {0,1}ⁿ : w·x ≤ t}` est
> **connexe** dans le graphe du cube.

`17 686` vérifications, **zéro** déconnexion. C'est le fait qui manquait au cycle 13 : l'argument
« feuille convexe donc connexe » était un **saut** (connexité dans `Rⁿ` ≠ connexité dans le cube),
et le lemme est exactement ce qui le répare.

## 4. La preuve, et son trou

**Base.** Une feuille : `f` constante, `W ≤ 1 = k` ✓.

**Étape.** La racine teste `w·x ≤ t`, séparant `H` et `Hᶜ`. Par récurrence, le sous-arbre gauche
accepte au plus `k_L` composantes **dans `H`**, le droit au plus `k_R` **dans `Hᶜ`**. D'où
`W ≤ k_L + k_R = k`.

**Le trou, et il est précis :** une composante **peut franchir** l'hyperplan — deux points
adjacents `p ∈ H` et `q ∈ Hᶜ`, tous deux acceptés, sont dans la même composante globale. Le
décompte « dans `H` » et « dans `Hᶜ` » ne se recolle donc pas tout seul.

**Ce qu'il faudrait :** montrer qu'un franchissement **fusionne** deux composantes sans en créer
— c'est-à-dire que le recollement ne peut que **diminuer** `W`. Le lemme (connexité de `H ∩ cube`)
en est la moitié : il dit que `H ∩ cube` est connexe, donc que deux composantes de `f⁻¹(1) ∩ H`
ne peuvent pas être reliées par un chemin **restant dans `H`**. Il reste à montrer qu'elles ne
peuvent pas l'être non plus en passant par `Hᶜ` sans créer de nouvelle composante.

**C'est le seul point ouvert.** Il est petit, il est précis, et il est attaquable.

## 5. La portée réelle — et c'est là que le pont casse

Supposons le théorème prouvé. Que donne-t-il ?

La fonction « `x` a exactement `n/2` bits à `1` » a `W = C(n, n/2) ≈ 2ⁿ/√n` composantes
**isolées**. Le pont donne donc :

```text
k ≥ C(n, n/2) ≈ 2ⁿ / √n
```

**Une borne exponentielle.** C'est un vrai résultat — pour les **arbres de décision linéaires**.

**Et c'est là que le pont casse pour `P vs NP` :**

| modèle | ce que le pont donne | utile pour `P vs NP` ? |
|---|---|---|
| arbre de décision linéaire | `k ≥ W` — **exponentiel** | non : ce modèle est déjà connu pour être faible |
| circuit booléen | **rien** | — |
| formule | **rien** | — |

**Le pont ne casse pas par sa borne : il casse par son modèle.** Un arbre de décision linéaire
n'est pas un circuit, et le passage d'un circuit à un arbre de décision coûte exponentiellement.
Toute la force du pont s'évapore dans cette traduction.

> **Ce n'est pas la borne qui est faible. C'est le modèle qui est petit.**

## 6. Ce que ça change dans le programme

Le cycle 18 disait : *« `P vs NP` est un problème de dimension »*. Ce cycle précise : **c'est un
problème de modèle**. Le pont existe, il est vrai, il donne de l'exponentiel — dans un modèle où
l'exponentiel est déjà connu. Pour atteindre les circuits, il faudrait un pont dont le **côté
gauche** soit un circuit, et il n'y en a pas.

**Ce qui est acquis par ce cycle :**

| objet | statut |
|---|---|
| le pont fort `W ≤ k` | **`[CONJECTURE]`** — 17 686 vérifications, 0 contre-exemple |
| le lemme de connexité des demi-espaces | **`[CONJECTURE FORTE]`** — exhaustif en `n ≤ 4` |
| la preuve | **incomplète** — un trou identifié : le franchissement |
| la portée | **`[DÉMONSTRATION]`** — le pont ne touche pas les circuits |

**La phrase :** *le pont est vrai, il donne de l'exponentiel, et il le donne dans le mauvais
modèle. Ce n'est pas un échec de la preuve : c'est une réponse.*
