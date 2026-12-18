# Protocole v2 — cycle 24 : le cas `N = 1`, et une cible corrigée

`RESULTATS-ECHEC-01.txt` : `ZeroDivisionError` à `n = 1` pour la structure « chemin ».

## La faute

Pour `n = 1`, le chemin a **un seul sommet** : `N = 1`, donc `log₂ N = 0`, et `ρ = d / log₂N`
n'a pas de sens. Ce n'est pas une erreur de calcul : `ρ` mesure un rapport de **croissance**, il
n'est défini que pour `N ≥ 2`.

## La correction

Domaine `n = 2..21` (20 valeurs). Lots : `A` sur `n = 3..21` (19 comparaisons), `B` sur les 20
valeurs. Total : `(19 + 20) × 6 = 234`.

La cible passe de `240` à **`234`**, et le protocole v1 est conservé avec sa cible fausse.
