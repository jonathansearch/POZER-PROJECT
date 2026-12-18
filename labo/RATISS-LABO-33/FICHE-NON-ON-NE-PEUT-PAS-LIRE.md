# FICHE — Non : la difficulté ne se lit pas sans chercher

**RATISS Labs · cycle 33 · 16 décembre 2026**

---

## 1. La dernière question ouverte, et sa réponse

Après huit familles d'invariants réfutées en **corrélation**, il restait une porte : peut-être
qu'un invariant ne **ordonne** pas finement mais **sépare** grossièrement. La question pratique —
*« puis-je savoir si cette couche va être dure, sans la chercher ? »* — est une question de
**classification**.

Réponse : **non.** Et cette fois, avec un test de signification.

## 2. Le dispositif

`161` couches (`n = 12..16`, `δ = 2,5 ; 3,0 ; 3,5`), huit invariants bon marché dont un
**témoin constant**, la difficulté **rangée à l'intérieur de chaque cellule** (l'épaisseur ne peut
pas servir de raccourci), séparation **entraînement / test** `80 / 81`, seuil choisi **sur
l'entraînement seulement**.

## 3. Les résultats

| invariant | exactitude équilibrée au test | p (permutation) |
|---|---|---|
| **témoin constant** | **0,500** | 1,000 |
| écart-type des occurrences | 0,509 | 0,473 |
| points de bord | 0,529 | 0,403 |
| littéraux purs | 0,508 | 0,358 |
| gel à `k = 16` | 0,538 | 0,289 |
| occurrence maximale | 0,540 | 0,244 |
| `λ₂` | 0,518 | 0,423 |
| **grappes** | **0,569** | **0,184** |

**Aucun classifieur n'est significatif.** Le meilleur (`grappes`, `0,569`) a `p = 0,184` : avec
`81` couches de test, ce n'est pas distinguable du hasard.

Et le **témoin constant donne exactement `0,500`** — la métrique est juste, et elle dit bien que
« ne rien savoir » vaut `0,5`.

## 4. Ce que ça ferme

| question | réponse |
|---|---|
| un invariant **corrèle**-t-il avec la difficulté ? | **non** (8 familles, 0 survivant) |
| un invariant **classe**-t-il la difficulté ? | **non** (8 invariants, p > 0,05) |
| cela tient-il **en grand** ? | **non** (le survivant du cycle 31 tombe à `n = 16..20`) |
| cela tient-il avec **deux thermomètres** ? | **non** (sauf la position, voir plus bas) |

> **La difficulté d'une couche ne se lit pas depuis la couche. Elle ne se lit que depuis la
> recherche.**

C'est une affirmation **mesurée**, pas une opinion : huit invariants, deux thermomètres, deux
échelles, séparation entraînement/test, test de permutation. Et c'est la forme de la **barrière
des preuves naturelles**, atteinte par l'expérience et non par la citation.

## 5. Ce qui reste — le seul actif

| objet | statut |
|---|---|
| pont `k ≥ log₂W`, comptage, contractilité | `[DÉMONSTRATION]` |
| trois régimes, grille serrée | `[CALCUL]` |
| **les deux bords** (impossibilité / viscosité) | **`[CALCUL]` — deux protocoles** |
| tout invariant de difficulté | **`[RÉFUTÉ]`** |

Ce qui tient n'est pas un **prédicteur**, c'est une **position** : la difficulté vit **au bord du
fluide**. Et une position ne se lit pas sur une couche isolée : elle se lit sur une **famille**.

## 6. La phrase

> **Le programme a cherché huit fois un thermomètre pour la difficulté. Il n'y en a pas. Ce qu'il
> a trouvé, c'est une carte : la difficulté n'est pas une température, c'est un rivage.**
