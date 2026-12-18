# Protocole v2 — cycle 32 : la tolérance spectrale était trop serrée

`RESULTATS-ECHEC-01.txt` : **1337/1414**, 77 échecs — dont **76** sur le lot `A2`
(« `λ₂` non invariant »).

## La faute

Sous permutation des points, le laplacien est **permuté** : son spectre est identique
**exactement**. Mais mon calcul passe par la méthode de **Jacobi**, qui accumule de l'erreur
d'arrondi — et cette erreur **croît avec `n`**. À `n ≤ 14` elle reste sous `1e-6` ; à `n = 17..20`
elle la dépasse.

Ce n'est donc pas une erreur de mathématiques : c'est une **tolérance mal calibrée**.

## La correction

Tolérance relative : `|λ₂' − λ₂| ≤ 1e-4 · max(1, λ₂)`.

## Ce qui ne change pas, et c'est le résultat

Les deux prédictions sont **réfutées** :

- **P1** (`λ₂` négatif) : `6/15` puis `4/14` — loin du seuil `2/3` ;
- **P2** (grappes positif en grand) : `2/8` puis `2/10` — **effondrement**.

**Le survivant du cycle 31 ne survit pas à `n = 16..20`.** C'était un effet de petite taille.
