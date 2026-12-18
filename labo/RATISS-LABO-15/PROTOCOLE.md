# Protocole — cycle 15 : cinq définitions candidates de « couche », comparées

## Statut de ce cycle

Ce n'est pas un cycle de preuve, c'est un cycle de **conception**. Sa valeur est le **menu**,
pas le nombre de contrôles. Cible : `50/50` contrôles structurels + une table de comparaison
qui sert de base au choix de Jonathan.

## La question

« Une couche d'hyper-triangles » peut vouloir dire au moins cinq choses. Chacune est
calculable, et chacune **ne dit pas la même chose**. On les calcule toutes sur la même
famille d'exemples : les triplets `(a,b,c)` de somme `≤ N`, pour `N = 3..12`.

- **A — seuil.** Une couche = les valeurs présentes jusqu'au seuil `k`. Profil :
  `β₀(k)` du graphe des valeurs qui apparaissent ensemble dans un triplet.
- **B — médian.** Une couche = une demi-rotation. Profil : les chiffres binaires de `N`
  (les centres successifs).
- **C — intersection.** Une couche = la famille des triplets de maximum `≤ k`. Profil :
  `β₀(k), β₁(k)` du graphe d'intersection (deux triplets sont liés s'ils partagent deux
  valeurs).
- **D — orbite.** Une couche = une distance dans le graphe des transferts. Profil : la
  taille de chaque couche de parcours en largeur depuis `(N,0,0)`.
- **E — composante.** Une couche = une composante connexe du graphe des transferts qui
  préservent le pgcd. Profil : `β₀ = 1 + #{compositions de pgcd > 1}`.

## Contrôles fixés (50)

Pour chaque `N` et chaque candidat, une propriété structurelle qui **doit** tenir :

- A : `β₀(k)` est décroissant en `k` (propriété de filtration). `10`.
- B : les chiffres reconstruisent `N` : `N = Σ 2^{k−1} C_k`. `10`.
- C : `β₀(k)` est décroissant en `k`. `10`.
- D : la somme des tailles de couches égale le nombre d'états. `10`.
- E : `β₀ = 1 + #{pgcd > 1}` (formule du cycle 14). `10`.

## Ce que la sortie doit permettre

Un tableau où Jonathan voit, pour chaque `N`, les cinq profils côte à côte, et combien de
valeurs **différentes** chaque profil contient. Un profil constant ne porte aucune
information : c'est une définition qui ne distingue rien.

## Commande

`python RATISS-LABO-15/couches.py` — calcul exact, < 60 s.
