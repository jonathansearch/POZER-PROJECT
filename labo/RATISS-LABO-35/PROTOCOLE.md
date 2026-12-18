# Protocole — cycle 35 : l'instrument d'abord — le bord jusqu'à n = 40

## Pourquoi ce cycle

Le cycle 34 a mesuré le recul du bord (`0,54`) mais a déclaré **l'exposant non identifiable** :
sept points entre `n = 8` et `n = 20`, c'est trop court. La conclusion était : *« il faut de la
taille, pas de l'inspiration »*.

Ce cycle **construit l'instrument** et porte la mesure à `n = 40`.

## L'instrument

Un `DPLL` avec propagation unitaire et branchement sur la variable la plus fréquente, à
**plafond de nœuds** (`20 000`). Les couches non décidées sous le plafond sont comptées **à part**
— elles ne sont ni satisfiables ni insatisfiables dans la mesure, et leur proportion est publiée.

## Le dispositif

- `n = 12, 16, 20, 24, 28, 32, 40` ;
- `40` couches par point, `5` étapes de bissection sur `δ ∈ [3,8 ; 5,2]` (résolution `0,044`) ;
- `δ_bord(n)` = densité où le taux de satisfiabilité décidée vaut `0,5` ;
- ajustement `δ_bord(n) = δ∞ + b·n^(−θ)`, balayage `θ ∈ [0,1 ; 3,0]`, **et signalement si
  l'optimum tombe sur une borne**.

## Lots

- **A** (7) : le taux décroît avec `δ` (tolérance d'échantillonnage `2/40`).
- **B** (7) : la proportion de couches **non décidées** reste sous `10 %`.
- **C** (1) : le bord recule globalement (`δ_bord(12) − δ_bord(40) > 0,2`).

## Cible, commande

- Total : `15`. Cible **15/15**.
- Commande : `python RATISS-LABO-35/bord_jusqu_a_40.py`, CPU, < 280 s.
