# FICHE — La loi 2 est réfutée : le dossier V9 est clos

**RATISS Labs · cycle 39 · 16 décembre 2026**

---

## 1. La dernière loi survivante

Des quatre lois du portfolio V9, trois étaient tombées (cycles 21-22). La **loi 2** — le gap de
Hodge — n'avait jamais été testée sur une population **non dégénérée**.

## 2. Premier essai : dégénéré, comme au cycle 21

`n = 4`, `m = 8`, `2 000` couches : **`2 000` calmables, `0` impossible**.

> Population **dégénérée** : aucune collision mixte n'est possible, par construction. Le verdict
> « la loi 2 survit » était **vide**.

**C'est exactement la faute du cycle 21** (`255/256` satisfiables). Elle est revenue. J'ai ajouté le
contrôle qui manquait : *la classe minoritaire doit dépasser `20 %`*.

## 3. Le balayage, et il est décisif

| `n` | `δ` | calmables / 300 | graphe complet ? | valeurs de `λ₂` | collisions mixtes |
|---|---|---|---|---|---|
| 4 | 3,0 | 295 | **300/300** | 1 | **1** |
| 4 | 4,5 | 249 | **300/300** | 1 | **1** |
| 5 | 4,0 | 261 | 294/300 | 2 | **2** |
| 5 | 4,5 | 239 | 296/300 | 2 | **2** |
| 6 | 3,0 | 299 | 239/300 | 4 | **1** |
| 6 | 4,5 | 230 | 289/300 | 2 | **2** |
| 6 | 5,0 | 169 | 297/300 | 2 | **2** |

**Une collision mixte à chaque point.** Et une raison structurelle : à `n = 4`, le graphe de
co-occurrence est **toujours complet**, donc `λ₂ = 4` **constant** — l'invariant est **aveugle**.

## 4. Le verdict

> **La loi 2 est `[RÉFUTÉ]`.**

Et le **dossier V9 est clos** :

| loi | statut | cycle |
|---|---|---|
| 1 — Vietoris-Rips à `ε = 1` | **`[RÉFUTÉ]`** | 22 |
| 2 — gap de Hodge | **`[RÉFUTÉ]`** | **39** |
| 3 — entropie des barres | **`[RÉFUTÉ]`** | 21 |
| 4 — moteur de résolution | **`[VIDE]`** (`pass`) | 21 |
| lemme 5 — la circularité | **`[RÉFUTÉ]`** | 20 |

**Quatre lois, une vide, un lemme circulaire : le dossier est entièrement clos.**

## 5. Ce que ça ne dit pas

Que la topologie **en général** est inutile. Ça dit que **ces quatre invariants-là**, sur **ces
populations-là**, ne séparent pas. Et que le gap de dimension 0 du graphe de co-occurrence est
**structurellement aveugle** au seuil, parce que le graphe y est complet.

**La leçon.** L'invariant s'effondre exactement là où le problème est difficile — c'est la même
phrase que le cycle 22, et elle vaut pour les quatre lois.
