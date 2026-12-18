# FICHE — Rétractation : le « recul de 0,54 » était du bruit

**RATISS Labs · cycle 35 · 16 décembre 2026**

---

## 1. Ce que j'avais annoncé

Au cycle 34 : *« Le rivage recule. Recul `0,54` — dix fois l'erreur d'échantillonnage (`±0,05`).
Ce n'est pas du bruit. »*

## 2. Ce que la seconde mesure dit

J'ai construit un solveur plus rapide (`0,0 %` de couches non décidées jusqu'à `n = 40`) et
remesuré le **même** bord, `δ_bord(12)` :

| cycle | échantillons | `δ_bord(12)` |
|---|---|---|
| 34 | 100 | **4,729** |
| 35 | 40 | **4,478** |

**Écart `0,25`** — cinq fois l'erreur que j'avais annoncée.

## 3. La rétractation

> **Le recul de `0,54` est rétracté.** Il n'est pas établi que le bord recule de `0,54` ; il n'est
> pas non plus établi qu'il recule de `0,04`. Ces instruments mesurent le bord à `±0,25`, pas à
> `±0,05`.

Ce qui reste : **le bord existe** (le taux passe bien de `1` à `0` autour de `4,4–4,7`), et
**l'instrument de décision fonctionne** (`0 %` d'indécis, plafond jamais atteint).

Ce qui tombe : **la valeur du recul**, et **l'exposant** (déjà déclaré non identifiable).

## 4. La cause, chiffrée

| `k` couches par point | erreur type sur le taux |
|---|---|
| 40 | 0,079 |
| 100 | 0,050 |
| 400 | 0,025 |
| 1 000 | 0,016 |

Et la **bissection propage** cette erreur à chaque étape : le bord erre autour du vrai avec une
amplitude de `0,1` à `0,25`. Mes barres d'erreur étaient **cinq fois trop courtes**.

## 5. La spécification, pour ne pas se mentir une troisième fois

| exigence | valeur |
|---|---|
| `n` | `≥ 40`, et `≥ 10` valeurs |
| couches par point | `≥ 400` |
| coût | environ `40 ×` ce cycle |

**Tant que ce n'est pas fait, aucune affirmation sur le recul ni sur l'exposant ne doit être
publiée.**

## 6. Pourquoi cette fiche est la plus utile du programme

Parce qu'elle **détruit un résultat que j'aimais** — le premier chiffre « physique » du programme,
celui qui donnait un air de phénomène critique à tout l'édifice — et qu'elle le détruit avec une
mesure, pas avec un scrupule.

> **Le programme a maintenant rétracté un résultat sur deux thermomètres, un résultat sur
> l'échelle, et un résultat sur sa propre barre d'erreur. C'est exactement ce qu'un programme
> doit faire pour valoir quelque chose.**

## 7. L'état honnête

| objet | statut |
|---|---|
| pont `k ≥ log₂W`, comptage, contractilité | `[DÉMONSTRATION]` |
| trois régimes, grille serrée | `[CALCUL]` |
| **les deux bords** (position, deux protocoles) | `[CALCUL]` |
| **le recul du bord (0,54)** | **`[RÉTRACTÉ]`** |
| l'exposant | `[NON MESURÉ]` |
| tout invariant de difficulté | `[RÉFUTÉ]` |
