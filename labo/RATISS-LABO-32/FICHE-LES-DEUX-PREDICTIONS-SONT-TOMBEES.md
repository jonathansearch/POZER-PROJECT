# FICHE — Les deux prédictions sont tombées : le survivant était une illusion de petite taille

**RATISS Labs · cycle 32 · 16 décembre 2026**

---

## 1. La règle du cycle : prédire avant de mesurer

Le cycle 31 avait laissé un survivant (les grappes) — mais avec un critère choisi **après** les
données. Ce cycle écrit **deux prédictions avant toute exécution**, avec leur signe :

- **P1** : `λ₂` (connectivité) corrèle **négativement** avec la difficulté — une couche bien
  connectée se mélange vite.
- **P2** : le nombre de **grappes** corrèle **positivement**, **et cela tient à `n = 16..20`**.

Critère : accord de signe aux deux thermomètres dans **≥ 2/3** des cellules, **dans les deux
graines**.

## 2. Les résultats

### P1 — `λ₂` négatif

| graine | cellules conformes |
|---|---|
| `20261216` | **6 / 15** |
| `424242` | **4 / 14** |

Seuil exigé : `10/15`. **RÉFUTÉE.**

### P2 — grappes positif, en grand

| graine | cellules conformes |
|---|---|
| `20261216` | **2 / 8** |
| `424242` | **2 / 10** |

Seuil exigé : `5/8`. **RÉFUTÉE — et de loin.**

## 3. Ce que ça veut dire, et c'est la fin d'une piste

Le survivant du cycle 31 **ne survit pas à `n = 16..20`**. Ses corrélations passent de `8/15`
et `9/15` à `2/8` et `2/10` — **sous le hasard**.

> **Le morcellement de l'espace des solutions était un effet de petite taille.**

C'est exactement le mode d'échec annoncé au cycle 28 : *« si le signal ne tient pas en grand,
c'est une illusion de petite taille »*. La prophétie s'est réalisée — sur l'invariant lui-même.

## 4. Le bilan complet du programme, et il est net

| famille | statut | ce qu'elle dit |
|---|---|---|
| pont `k ≥ log₂W` | `[DÉMONSTRATION]` | une borne sur un modèle restreint |
| comptage, contractilité | `[DÉMONSTRATION]` | deux décodeurs impossibles |
| trois régimes, grille serrée | `[CALCUL]` | la structure du pont en petite dimension |
| **les deux bords** | `[CALCUL]` | la difficulté est **au bord du fluide** |
| backbone | `[FRAGILE]` | ne tient pas au second thermomètre |
| **six invariants locaux** | `[RÉFUTÉ]` | aucun ne prédit |
| **grappes** | **`[RÉFUTÉ EN GRAND]`** | illusion de petite taille |
| **`λ₂`** | **`[RÉFUTÉ]`** | la connectivité ne prédit pas |

## 5. Ce qui reste, et c'est le vrai acquis

**Aucun invariant de difficulté ne survit.** Ni local, ni global, ni spectral, ni topologique,
ni statistique. Sur huit familles testées, **zéro survivant à deux échelles**.

Ce qui tient encore n'est pas un invariant : c'est une **structure**.

> **La difficulté n'est pas une quantité qu'on mesure sur une couche. C'est une position : au
> bord du fluide, là où la couche est à demi-pleine et visqueuse.**

C'est la seule chose que deux protocoles différents ont confirmée (cycle 26). Et c'est une
**localisation**, pas un **prédicteur** — ce qui est beaucoup plus faible, et beaucoup plus sûr.

## 6. La leçon, en une ligne

> **Huit familles d'invariants, deux échelles, deux thermomètres : le terrain est vide. Le
> programme sait maintenant exactement où est le mur — et ce n'est pas là où on le cherchait.**
