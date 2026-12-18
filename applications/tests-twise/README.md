# Tests `t-wise` — la section **contraintes industrielles**

> Une section de RATISS. Les points sont des **paramètres**, les polarités leurs **valeurs**, et
> les tuples à couvrir sont… **les triangles de la langue quand `t = 3`.**
> Voir `../../langue/README.md` pour la langue entière.

**Pour qui** : tests logiciels, hardware, configurations, protocoles.
**Le problème réel** : *« je ne peux pas tester les 59 049 configurations ; lesquelles tester ? »*

---

## L'encodage

| RATISS | tests `t-wise` |
|---|---|
| points | les paramètres (colonnes) |
| polarités | les valeurs possibles de chaque paramètre |
| couche | les `t`-tuples à couvrir |
| **triangles** | **les tuples quand `t = 3`** |
| **densité** | `t` — la force |
| objectif | couvrir **tous** les `t`-tuples avec le moins de lignes |

## Le résultat : `20` tests au lieu de `59 049`

| `k` | `v` | `t` | lignes | `v^t` | ratio | exhaustif `v^k` | **compression** |
|---|---|---|---|---|---|---|---|
| 6 | 2 | 2 | 7 | 4 | 1,75 | 64 | **9×** |
| 6 | 2 | 3 | 15 | 8 | 1,88 | 64 | **4×** |
| 8 | 2 | 2 | 8 | 4 | 2,00 | 256 | **32×** |
| 8 | 2 | 3 | 14 | 8 | 1,75 | 256 | **18×** |
| 6 | 3 | 2 | 15 | 9 | 1,67 | 729 | **49×** |
| 8 | 3 | 2 | 18 | 9 | 2,00 | 6 561 | **364×** |
| **10** | **3** | **2** | **20** | **9** | **2,22** | **59 049** | **2 952×** |
| 6 | 4 | 2 | 27 | 16 | 1,69 | 4 096 | **152×** |
| 8 | 4 | 2 | 30 | 16 | 1,88 | 65 536 | **2 185×** |

**Couverture : `100 %` sur les neuf cas.**

> **`10` paramètres à `3` valeurs : `20` tests au lieu de `59 049`, et toutes les paires sont
> couvertes.**

## Deux constats sur la mesure

**① Le glouton est à `1,67 – 2,22` fois la borne `v^t`.**

| ratio | min | max | moyenne |
|---|---|---|---|
| lignes / `v^t` | 1,67 | 2,22 | **≈ 1,90** |

**Une constante remarquablement stable.** Le glouton n'est pas optimal, mais il est **toujours**
à moins de `2,3` fois du plancher.

**② La compression explose avec `k`, et c'est de la forme `v^(k−t)`.**

| `k` | 6 | 8 | **10** |
|---|---|---|---|
| compression (`v=3`, `t=2`) | 49× | 364× | **2 952×** |

Chaque paramètre ajouté **multiplie** le gain. C'est la raison d'être de la méthode.

## Le lien avec la langue, et il est direct

`t = 2` → couvrir toutes les **paires** (les arêtes).
`t = 3` → couvrir tous les **triangles**.

> **La couverture `3-wise` est exactement « couvrir tous les triangles » — l'objet natif de
> RATISS.** Le langage a été construit sur des triangles ; ici, les triangles sont **les tests à
> écrire**.

Et `t` est la **densité** de la couche : plus `t` est grand, plus la couche est épaisse, plus le
coût monte comme `v^t`. C'est le même paramètre que dans la section binaire, avec un autre sens.

## Ce que la section apporte à la langue

| constat | conséquence |
|---|---|
| `t` est une **densité** | le même paramètre que `δ`, mais il compte des tuples |
| le coût suit `v^t` | le **bord** est ici un bord de coût, pas de faisabilité |
| le glouton est à `≈ 1,9×` du plancher | **la couverture minimale est presque atteignable** |

> **Ici, il n'y a pas de bord d'impossibilité : il y a un bord de coût.** La langue le dit aussi.

## Fichiers

| fichier | rôle |
|---|---|
| `twise.py` | couverture gloutonne, comptage des tuples, borne `v^t` |
| `resultats/MESURE.txt` | les neuf cas, avec compression |

## Limites

- le glouton est **aléatoire** (`200` candidats par étape) : deux exécutions diffèrent ;
- pas de **contraintes d'exclusion** entre valeurs (un vrai système a des combinaisons interdites) ;
- pas de comparaison avec les meilleurs algorithmes (IPOG, `t-wise` exacts).

## Ce qui reste à faire

| étape | état |
|---|---|
| contraintes d'exclusion (« `a` interdit avec `b` ») | ⏳ c'est là que la langue devient utile |
| comparer à IPOG | ⏳ |
| sortie lisible (un fichier de tests généré) | ⏳ |
