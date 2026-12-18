# Protocole — cycle 34 : l'exposant du rivage

## Ce qu'on mesure enfin

Les cycles 25 à 33 ont établi que la difficulté est une **position** dans une famille, pas une
propriété d'une couche. Alors la question devient quantitative :

> **Où est le bord, et comment se déplace-t-il quand la couche grandit ?**

Si le bord est un vrai phénomène critique, sa position doit suivre une **loi d'échelle** :

```text
δ_bord(n) = δ∞ + b · n^(−θ)
```

`δ∞` est la position asymptotique (le vrai seuil), `θ` l'**exposant**. Mesurer `θ`, c'est
transformer « ça se comporte comme un phénomène critique » en **un nombre**.

## Le dispositif

- `n = 8, 10, 12, 14, 16, 18, 20` ;
- pour chaque `n`, **bissection** sur `δ ∈ [3,0 ; 6,0]` pour trouver `δ_bord(n)` où le taux de
  satisfiabilité vaut `0,5`, avec `100` couches par point (graine fixée) ;
- ajustement `δ_bord(n) = δ∞ + b·n^(−θ)` par **balayage de `θ`** et moindres carrés sur `δ∞` et
  `b`.

## Lots

- **A** (7) : pour chaque `n`, le taux de satisfiabilité **décroît** avec `δ` (avec tolérance
  d'échantillonnage `2/100`).
- **B** (7) : la bissection encadre `0,5` : `taux(gauche) ≥ 0,5 ≥ taux(droite)` à l'arrivée.
- **C** (1) : `δ_bord` **décroît** avec `n` (le rivage recule vers sa position asymptotique).

## Cible, commande

- Total : `15`. Cible **15/15**.
- Commande : `python RATISS-LABO-34/exposant.py`, CPU, < 280 s.

## Ce que le cycle tranche

Si `δ_bord(n)` décroît et suit une loi d'échelle avec un exposant mesurable, alors **la position
est une grandeur physique** — et le programme passe d'une carte qualitative à une **mesure
quantitative** du rivage.
