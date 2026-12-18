# FICHE — Le tamis est vide : aucun invariant bon marché ne prédit

**RATISS Labs · cycle 30 · 16 décembre 2026**

---

## 1. La machine

Le cycle 29 a imposé la règle : **deux thermomètres ou rien**. Ce cycle en fait un tamis
systématique. Six invariants, tous calculables **sans énumérer**, deux thermomètres, seize
cellules `(n, δ)`.

| invariant | dans la langue |
|---|---|
| `δ` | l'épaisseur |
| écart-type des occurrences | la **régularité** |
| points dans un seul triangle | les **points de bord** |
| littéraux purs | les points **forcés d'emblée** |
| gel estimé à `k = 16` | les **points figés** |
| occurrence maximale | le **point le plus chargé** |

Thermomètres : **T1** départ au hasard ; **T2** perturbation → retour (verres de spin).

## 2. Le verdict, sans habillage

| invariant | cellules où les deux thermomètres sont d'accord | verdict |
|---|---|---|
| `δ` | **0 / 6** | tombé |
| écart-type | 1 / 6 | tombé |
| points de bord | **0 / 6** | tombé |
| littéraux purs | 2 / 6 | tombé |
| gel à `k = 16` | 1 / 6 | tombé |
| occurrence maximale | 2 / 6 | tombé |

**AUCUN SURVIVANT.**

Et le détail est plus net encore : les signes **changent d'une cellule à l'autre** pour le même
invariant. L'occurrence maximale donne `−0,34/−0,64` à `(12 ; 3,5)` puis `−0,45/+0,57` à
`(14 ; 3,0)`. Ce n'est pas du bruit autour d'un signal : **c'est l'absence de signal**.

## 3. Ce que ça veut dire

> **Aucun invariant bon marché ne prédit la difficulté d'une couche.**

Six candidats, tous plausibles, tous réfutés. Le terrain est **vide** — et ce n'est pas une
opinion, c'est un tamis qui a fonctionné.

C'est exactement la forme de la barrière des preuves naturelles, mais **mesurée de l'intérieur** :
une propriété à la fois simple (calculable vite) et utile (qui sépare, qui prédit) n'existe pas
dans la batterie testée.

## 4. Ce qui reste debout dans tout le programme

| objet | statut | pourquoi il tient |
|---|---|---|
| le pont `k ≥ log₂W` | `[DÉMONSTRATION]` | preuve en cinq lignes |
| les trois régimes | `[CALCUL]` | arithmétique entière exacte |
| la grille serrée à `n/(n!)^{1/n}` | `[CALCUL]` | vérifié pour toute taille |
| le décodeur tué par comptage | `[DÉMONSTRATION]` | lemme d'injection |
| **les deux bords** | `[CALCUL]` | **mesuré avec deux protocoles** |
| backbone prédictif | `[FRAGILE]` | ne survit pas au second thermomètre |
| les six invariants de ce cycle | **`[RÉFUTÉ]`** | tamis à deux thermomètres |

## 5. La phrase à retenir

> **Le programme a maintenant une carte du vide : il sait où ne pas chercher.**

Ce n'est pas un échec. C'est un **gain d'information négatif** : six pistes fermées proprement,
une méthode qui fonctionne, et un critère (deux thermomètres) qui ne laissera plus passer une
corrélation de complaisance.
