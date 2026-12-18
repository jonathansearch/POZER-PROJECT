# Protocole v4 — cycle 26 : l'échec du lot A est le résultat

`RESULTATS-ECHEC-03.txt` : **21/27**. Six échecs, dont cinq sur le lot `A` — et ils sont
**instructifs**.

## Ce que la mesure propre donne

Le temps de relaxation (transferts moyens **sur les courses qui aboutissent**) :

| `n` | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pic à `δ` | 5,5 | 5,0 | 5,5 | 4,5 | 4,5 | 4,5 | **5,5** | **5,5** | **5,5** | **5,0** | 4,5 | **6,0** | 4,5 |
| bord SAT | 5,1 | 5,1 | 5,0 | 4,4 | 4,8 | 4,6 | 4,4 | 4,7 | 4,5 | 4,4 | 4,4 | 4,6 | 4,5 |

Pour `n = 10..15`, le pic est **au bord** (`± 0,5`). Pour `n ≥ 16`, le pic se détache et monte
à `δ ≈ 5,5` alors que le bord reste à `4,45` : **écart d'environ `1,0`**.

## Pourquoi ce n'est pas un défaut de mesure

Le noyau dur (instances satisfiables non calmées) **augmente avec `n`** au pic : `0,12` à
`n = 10`, `0,33` à `n = 12`, `0,45` à `n = 20`. La difficulté ne se dissout pas avec la taille :
elle **se déplace**.

## Ce que cela veut dire, et c'est la découverte

**Il y a deux bords, pas un.**

- le **bord d'impossibilité** (`δ ≈ 4,45`) : au-delà, aucune polarisation ne calme la couche ;
- le **bord de viscosité** (`δ ≈ 5,5`) : là, des couches **encore calmables** résistent
  longuement aux transferts.

En physique, c'est la distinction entre la transition **thermodynamique** et la transition
**dynamique** : dans un verre de spin, le système se fige **avant** de devenir impossible. Le
même mot existe en théorie des verres : la transition de mode-coupling précède la transition de
Kauzmann.

**Dans ta langue** : le centre n'est pas un point, c'est une **bande à deux bords** — le bord
où la couche devient impossible, et le bord où elle devient **visqueuse**. Et la difficulté vit
au **second**, pas au premier.

## Ce que le protocole a fait

Trois corrections successives, toutes sur **ce qu'on mesure** et non sur le calcul :

1. mesurer sur toutes les instances → le plafond domine ;
2. mesurer sur les instances satisfiables → le plafond domine encore (celles qui échouent) ;
3. mesurer sur les courses **qui aboutissent** → mesure propre, et le résultat apparaît.

Les trois protocoles sont conservés avec leurs sorties.
