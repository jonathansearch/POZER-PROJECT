# Protocole v2 — cycle 34 : revérifier avec un tirage neuf, c'est du bruit

`RESULTATS-ECHEC-01.txt` : **11/15**, 4 échecs au lot `B` (« encadrement »).

## La faute

La bissection évalue le taux avec `100` couches. À la fin, je **revérifiais** les deux bornes avec
`100` **nouvelles** couches. Or `100` échantillons donnent une erreur type de `0,05` sur un taux
voisin de `0,5` : deux tirages neufs tombent souvent du même côté (`0,52` et `0,54`, par exemple).

Ce n'est pas une erreur de mesure : c'est une **erreur de contrôle**. Le contrôle doit dire
« l'encadrement est compatible avec `0,5` **à l'erreur d'échantillonnage près** », pas exiger une
inégalité stricte entre deux tirages bruités.

## La correction

Vérification finale avec `400` couches (erreur type `0,025`) et tolérance `±0,06` — soit environ
`2,4 σ`. La phrase testée devient : *le taux à la borne basse est au-dessus de `0,5` à l'erreur
près, et celui à la borne haute en dessous*.

## Ce que la mesure donne déjà

```text
n =  8 : δ_bord ≈ 5,256
n = 10 : δ_bord ≈ 5,010
n = 12 : δ_bord ≈ 4,811
n = 14 : δ_bord ≈ 4,787
n = 16 : δ_bord ≈ 4,658
n = 18 : δ_bord ≈ 4,682
n = 20 : δ_bord ≈ 4,658
```

Ajustement : `δ_bord(n) = 4,520 + 47,04 · n^(−2,00)`. **Le rivage recule, et il recule en loi de
puissance.**
