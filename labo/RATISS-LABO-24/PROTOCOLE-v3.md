# Protocole v3 — cycle 24 : `ρ` n'est pas monotone, il a une tendance

`RESULTATS-ECHEC-02.txt` : **232/234**, 2 échecs, `A grille n=7` et `n=15`.

## Ce que l'échec révèle

`ρ(grille) = (⌈log₂(n+1)⌉ + 2) / (2n)`. Quand `n + 1` franchit une puissance de deux, le
numérateur **gagne un bit** et `ρ` remonte localement :

```text
n = 6 : d = 5, ρ = 0,417      n = 7 : d = 6, ρ = 0,429   ← remontée d'un cran
n = 14 : d = 6, ρ = 0,214     n = 15 : d = 7, ρ = 0,233  ← idem
```

La décroissance est donc une **tendance**, pas une monotonie pas à pas. Mon contrôle exigeait
la monotonie : il était trop fort, pas faux dans son intention.

## La correction

Le lot `A` compare `ρ(n)` à `ρ(n+4)` — une fenêtre de quatre, qui absorbe les sauts d'un bit.
Domaine `n = 3..17` : `15` contrôles par structure, `90` au total. Lot `B` inchangé : `120`.

Cible : `210`. Le fait que `ρ` saute aux puissances de deux est **conservé comme propriété de la
mesure** : c'est une raison de plus pour ne conclure que sur les **exposants**, jamais sur les
valeurs.
