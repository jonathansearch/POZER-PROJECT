# Protocole v2 — cycle 12 : le diagnostic `P_sig` était vide, lot E ajouté

## Constat honnête sur le lot D

`RESULTATS-ECHEC-01.txt` n'est pas un échec de contrôle : **634/634**. Mais le diagnostic
`P_sig` rend `0/126` : sur les 126 quadruplets, l'argmax ne change jamais entre unités au
carré et unités de distance. La raison est structurelle — un nuage de 4 points ne produit
qu'une seule barre H₁ finie, donc il n'y a pas d'argmax à départager. Le diagnostic était
**vide par construction**, pas rassurant.

Je ne conclus pas « le paramétrage ne compte pas » à partir d'un lot incapable de le voir.
J'ajoute un lot construit, où la question a une réponse.

## Lot E — filtration explicite à deux barres (4 contrôles)

Deux carrés disjoints, poids d'arêtes choisis pour obtenir deux barres de longueurs
croisées :

```text
carré 1 : sommets 0..3, arêtes (0,1),(1,2),(2,3),(3,0) de poids 0 ; corde (0,2) de poids 4
carré 2 : sommets 4..7, arêtes (4,5),(5,6),(6,7),(7,4) de poids 16 ; corde (4,6) de poids 25
```

Barres H₁ attendues : `[(0,4), (16,25)]`. Donc

```text
L^{d²}_max = max(4−0, 25−16) = 9     (gagnée par le carré 2)
L^dist_max = max(√4−√0, √25−√16) = max(2, 1) = 2     (gagnée par le carré 1)
```

L'argmax **change** : `L₁^max` n'est pas un invariant du complexe, mais du couple
(complexe, paramétrage). C'est exactement l'avertissement de la partie IX, § 9.

Contrôles : barres H₁ égales à `[(0,4),(16,25)]` ; `L^{d²}_max = 9` ; `L^dist_max = 2`
(décidé par intervalles rationnels exacts) ; argmaxs différents.

## Cible corrigée

`634 + 4 = 638`. Cible **638/638**, 0 échec.
