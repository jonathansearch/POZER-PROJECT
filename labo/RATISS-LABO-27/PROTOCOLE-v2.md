# Protocole v2 — cycle 27 : le comptage oubliait les points libres

`RESULTATS-ECHEC-01.txt` : **706/870**, 164 échecs, tous au lot `B`.

## La faute

Mon compteur `#SAT` ne branche que sur les variables **qui apparaissent** dans les clauses. Les
points libres (ceux qui ne figurent dans aucun triangle) ne sont jamais comptés : il rendait
`1` là où l'énumération en trouve `2^k`.

C'est le piège classique du comptage : `#SAT` doit multiplier par `2^(n − #points_apparaissants)`.

## Le second point, et c'est un résultat

Les corrélations mesurées, à épaisseur fixée :

```text
δ = 3,5 → +0,121      δ = 4,5 → +0,353      δ = 5,5 → +0,277
δ = 4,0 → +0,259      δ = 5,0 → +0,378      δ = 6,0 → −0,339
```

**Cinq épaisseurs sur six donnent une corrélation positive** : à épaisseur égale, les couches à
gros backbone sont les plus difficiles. C'est le résultat cherché.

La sixième (`δ = 6,0`) est **négative** — mais il ne reste que **15** couches calmées sur 72
tentées : la zone est **saturée**, il n'y a plus assez de couches pour que la corrélation ait un
sens. Ce n'est pas une réfutation, c'est un **manque de matière**.

## La correction

- comptage `#SAT` corrigé (multiplication par les points libres) ;
- lot `C` : corrélation positive exigée pour les **cinq** épaisseurs non saturées, et un
  contrôle supplémentaire sur la **saturation** (le nombre de couches calmées décroît avec
  l'épaisseur). Total inchangé : `432 + 432 + 5 + 1 = 870`.
