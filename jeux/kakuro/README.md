# Kakuro — la section **quantités**

> Une section de RATISS. Les points sont ici des **cellules**, les polarités des **chiffres**.
> C'est la section de la **rotation simple** : la somme ne change pas.
> Voir `../../langue/README.md` pour la langue entière.

---

## L'encodage

| RATISS | kakuro |
|---|---|
| points | les cellules d'une piste |
| polarités | les chiffres `1..9`, **sans répétition** dans une piste |
| couche | les pistes (somme cible) et leurs intersections |
| **gel** | les cellules dont le chiffre est **forcé** par propagation |

## Résultat principal : **unicité ⟺ gel total**

`200` puzzles générés, `50` à solution unique :

| sur les `50` uniques | valeur |
|---|---|
| gel moyen | **`1,000`** |
| branchements moyens | **`0,00`** |

> **Dans cette famille, un puzzle a une solution unique si et seulement si la propagation seule
> le résout.** Le gel est **total** exactement quand la solution est unique.

Sur l'ensemble des `200` : `ρ(gel, branchements) = −0,811`.

## Deux résultats négatifs, et ils comptent

**① Une grille carrée (lignes + colonnes) est toujours sous-déterminée.**

| `n` | pistes | uniques |
|---|---|---|
| 3 | 6 | **0 / 30** |
| 4 | 8 | **0 / 18** |

Les sommes des lignes et des colonnes **ne déterminent jamais** les cases. Un vrai kakuro a des
**cases noires** et des pistes de **longueurs variées** — c'est ce qui contraint.

**② Toutes les dispositions ne se valent pas.**

| disposition | uniques | gel moyen |
|---|---|---|
| grille 3×3 lignes+colonnes | **0 / 30** | 0,004 |
| chaîne mixte (2 et 3) | 1 / 40 | 0,025 |
| arbre `3+2` | 2 / 40 | 0,134 |
| **chaîne de 2** | **24 / 40** | **0,600** |

**La disposition est le vrai paramètre du jeu**, pas la taille.

## Ce que ça dit de la langue

| constat | conséquence |
|---|---|
| dans cette section, le gel mesure **la solvabilité**, pas la difficulté | un puzzle unique est **toujours** facile |
| le kakuro n'a donc **pas de zone de viscosité** dans cette famille | pour avoir du dur, il faudrait **casser l'unicité** — mais alors ce n'est plus un puzzle |
| la disposition (le **graphe des pistes**) commande tout | c'est un objet de la langue : la **couche**, pas les points |

> **Le kakuro montre une limite de la langue : quand le gel est total, il n'y a plus de
> difficulté à mesurer.** Le gel mesure l'achèvement ; il ne peut pas mesurer un jeu qui est
> toujours achevé.

## Fichiers

| fichier | rôle |
|---|---|
| `kakuro.py` | moteur : séquences, propagation par piste, gel, solveur |
| `mesure.py` | campagne : unicité, gel, branchements |
| `resultats/DEMO.txt` | un puzzle commenté |
| `resultats/MESURE.txt` | la campagne (200 puzzles) |

## Ce qui reste à faire

| étape | état |
|---|---|
| vraie grille avec cases noires (pistes de 2 à 5) | ⏳ c'est là que se trouve la difficulté |
| génération à difficulté cible | ⏳ impossible tant que l'unicité force `gel = 1` |
| validation humaine | ⏳ |

## La leçon pour la langue

**Le gel n'est pas une mesure universelle.** Au sudoku il mesurait la difficulté (`ρ = −0,999`) ;
au mastermind il est tardif ; au kakuro il ne mesure que la solvabilité.

> **Chaque section a sa mesure — et certaines sections n'en ont aucune.**
