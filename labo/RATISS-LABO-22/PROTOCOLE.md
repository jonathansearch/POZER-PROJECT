# Protocole — cycle 22 : la loi 1 (ITC) face à une vraie population insatisfiable

## Pourquoi ce cycle

Le cycle 21 a mesuré les trois lois mesurables du noyau portfolio sur les 256 formules à trois
variables. Résultat :

| loi | valeurs distinctes | collisions mixtes SAT/non-SAT |
|---|---|---|
| **1 — β à ε=1** | 9 | **0** |
| 2 — λ₂ de Hodge | 7 | 1 |
| 3 — entropie des barres | 13 | 1 |

La loi 1 est la seule à **ne pas se contredire**. Mais avec `255` formules satisfiables et
**une seule** insatisfiable, l'absence de collision ne prouve presque rien. Il faut donc la
confronter à une population où l'insatisfiabilité est **massive**.

## Le dispositif

`n = 4` variables. Une clause à trois littéraux est représentée par l'ensemble des `2`
affectations de `{0,1}⁴` qui la **falsifient** ; la distance entre deux clauses est la distance
de Hamming minimale entre ces ensembles. Complexe de Vietoris-Rips à `ε = 1`, complexe de
drapeau, `β` calculé exactement (moteur du cycle 07).

Instances : `2000` formules tirées avec une graine fixée (`numpy` absent, générateur `random`
de la bibliothèque standard, graine `20261216`), `m ∈ {7,8,9}` clauses parmi les `32`
possibles. Satisfiabilité exacte par énumération des `16` affectations.

## Lots

- **A** (2000) : l'identité d'Euler `χ = β₀ − β₁ + β₂ = |sommets| − |arêtes| + |triangles|` pour
  chaque complexe.
- **B** (2000) : la signature `(β₀,β₁,β₂)` est invariante sous une permutation fixée des
  variables.

## Cible, commande

- Total : `4000`. Cible **4000/4000**, 0 échec.
- Commande : `python RATISS-LABO-22/loi1_vraie_population.py`, CPU, < 180 s.

## Ce que le cycle tranche

- Si une signature porte **à la fois** des instances satisfiables et insatisfiables, la loi 1
  est **réfutée** comme décodeur, sur une population non dégénérée.
- Si ce n'est pas le cas, la loi 1 est **non réfutée** — ce qui n'est pas une preuve, et le
  cycle le dira avec le nombre de valeurs distinctes (lemme de comptage du cycle 20).
