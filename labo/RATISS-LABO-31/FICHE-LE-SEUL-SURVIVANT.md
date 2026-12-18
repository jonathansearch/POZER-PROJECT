# FICHE — Le seul survivant : les grappes de l'espace des solutions

**RATISS Labs · cycle 31 · 16 décembre 2026**

---

## 1. La batterie non locale

Le cycle 30 avait vidé le terrain des invariants **locaux**. Ce cycle change d'échelle : six
invariants qui regardent la **couche entière**, et qui mesurent un **écart** — comme le pont de
Ben-Or.

| invariant | ce qu'il mesure |
|---|---|
| `λ₂ / n` | connectivité algébrique du graphe des points |
| **grappes** | **nombre de bassins de l'espace des solutions** |
| plus grande grappe | concentration |
| étalement | dispersion des distances entre solutions (paramètre `q`) |
| vide | écart entre distance max et min |
| backbone | témoin (connu `[FRAGILE]`) |

Deux thermomètres : `T1` départ au hasard, `T2` perturbation → retour.

## 2. Deux passages, deux graines

| invariant | accord de signe, graine A | accord de signe, graine B | verdict |
|---|---|---|---|
| `λ₂ / n` | 6 / 15 | **10 / 15** | instable |
| **grappes** | **8 / 15** | **9 / 15** | **SURVIT DEUX FOIS** |
| plus grande grappe | 8 / 15 | 7 / 15 | tombé |
| étalement | 9 / 15 | 6 / 15 | tombé |
| vide | 3 / 15 | 7 / 15 | tombé |
| backbone | 7 / 15 | 6 / 15 | tombé |

**Un seul invariant tient les deux passages : le nombre de grappes.**

## 3. Pourquoi c'est celui-là, et ce n'est pas un hasard

Les grappes, c'est la **fragmentation de l'espace des solutions** : combien de bassins séparés,
reliés seulement par des détours. C'est exactement l'ordre du **défaut de symétrie de réplique**
(RSB) des verres de spin — la théorie qui explique pourquoi un verre est dur : non pas parce
qu'il est grand, mais parce que son paysage d'énergie est **morcelé en vallées**.

> **La difficulté ne vient pas de la taille de l'espace. Elle vient de son morcellement.**

## 4. Les réserves, et elles sont réelles

1. **C'est à peine plus de la moitié** (`8/15`, `9/15`). Ce n'est pas un signal franc.
2. **Le critère a été choisi après avoir vu les données** (passage du tamis « positif » au tamis
   « de signe »). C'est pourquoi le test hors échantillon était obligatoire — et c'est ce test
   qui a éliminé deux des trois candidats.
3. **Quinze cellules, quatre à dix couches chacune.** L'échantillon est petit.
4. **`λ₂` progresse hors échantillon** (`6/15 → 10/15`) : il mérite son propre test, avec un
   protocole dédié, et pas un verdict dans la foulée des autres.

## 5. Statut, et il est le premier de ce genre

| objet | statut |
|---|---|
| les grappes | **`[CALCUL]` avec réserve** — seul invariant à survivre à deux passages |
| `λ₂` | `[HYPOTHÈSE]` — améliore hors échantillon, à tester seul |
| les quatre autres | `[RÉFUTÉ]` |
| le backbone | `[FRAGILE]` — confirmé fragile sur deux graines |

C'est le **premier invariant du programme à passer un test hors échantillon**. Il est faible,
mais il est **debout** — et il est celui que la physique des verres désignait d'avance.

## 6. La phrase

> **Le morcellement de l'espace des solutions est la première chose de ce programme qui survive
> à un test qu'on n'a pas choisi pour elle.**
