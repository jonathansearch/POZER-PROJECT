# Logigramme — la section **binaire**, mais par **implication**

> Une section de RATISS. Les points sont des **attributs** `(catégorie, valeur)`, les polarités des
> **maisons**. La contrainte n'est pas une exclusion comme au sudoku : c'est une **implication**
> (« à côté de », « à gauche de », « dans la même maison »).
> Voir `../../langue/README.md` pour la langue entière.

---

## L'encodage

| RATISS | logigramme |
|---|---|
| points | les `16` attributs (`4` catégories × `4` valeurs) |
| polarités | les `4` maisons possibles |
| couche | les indices : `fixe`, `même`, `voisin`, `gauche` |
| **gel** | les attributs dont la maison est **la même dans toutes les solutions** |

## Résultat principal : le gel discrimine **presque parfaitement**

`98` puzzles à solution unique :

| corrélation | valeur |
|---|---|
| **`ρ(gel, branchements)`** | **`−0,997`** |
| `ρ(nombre d'indices, branchements)` | `−0,111` |

**Le gel est un quasi-perfect discriminateur — comme au sudoku (`ρ = −0,999`).**
**Et le nombre d'indices ne prédit rien — comme au sudoku.** La même leçon, dans une famille de
contraintes **différente**.

## Le détail qui compte : plus d'indices ≠ plus de gel

| indices | gel | branchements | combien |
|---|---|---|---|
| 9 | **0,695** | 0,88 | 8 |
| 10 | 0,936 | 0,08 | 36 |
| 11 | **0,977** | 0,10 | 40 |
| 12 | **0,924** | 0,21 | 14 |

**`12` indices donnent moins de gel que `11`.** Le **type** d'indice compte, pas le nombre : un
`fixe` force une maison, un `voisin` force une relation.

> **Compter les indices, c'est compter les mots d'une phrase sans les lire.**

## Le problème, et il est dans le **générateur**

| fait | nombre |
|---|---|
| puzzles où le gel est **total** (`1,000`) | **88 / 98** |
| puzzles **sans aucun branchement** | **88 / 98** |

**`90 %` des puzzles sont saturés.** Mon générateur ajoute des indices jusqu'à l'unicité, puis
retire les redondants — et cette procédure **force** la propagation à tout résoudre.

> **La mesure est bonne ; c'est la population qui est saturée.** Pour avoir des logigrammes durs, il
> faut une **autre génération** : viser un gel cible, pas l'unicité.

C'est exactement le problème du sudoku (générer à difficulté cible), et la même réponse :
**il faut chercher, pas creuser.**

## Ce que ça dit de la langue

| constat | conséquence |
|---|---|
| le gel marche sur deux familles de contraintes **différentes** (exclusion, implication) | la mesure n'est pas un accident du sudoku |
| le nombre d'indices échoue dans les deux | l'intuition commune est fausse deux fois |
| la population est saturée à `90 %` | **la difficulté est rare** — c'est encore le bord |

> **Le gel n'est pas une propriété du jeu : c'est une propriété de l'endroit où le jeu se trouve
> par rapport à son bord.** Près du bord, le gel discrimine ; loin du bord, il sature.

## Fichiers

| fichier | rôle |
|---|---|
| `logigramme.py` | moteur : domaines, propagation (tout-différent, fixe, même, voisin, gauche), générateur |
| `mesure.py` | campagne : gel, branchements, corrélations |
| `resultats/DEMO.txt` | un puzzle complet, avec ses 11 indices et sa solution |
| `resultats/MESURE.txt` | la campagne (98 puzzles uniques) |

## Ce qui reste à faire

| étape | état |
|---|---|
| **génération à gel cible** (pas à unicité) | ⏳ c'est la clé pour avoir des puzzles durs |
| plus de maisons (5, 6) | ⏳ |
| validation humaine | ⏳ |
| indices négatifs (« n'est pas à côté de ») | ⏳ |
