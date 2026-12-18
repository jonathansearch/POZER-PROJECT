# Mastermind — la section **déduction**

> Une section de RATISS. Les points sont ici des **positions**, les polarités des **couleurs**.
> Voir `../../langue/README.md` pour la langue entière.

---

## L'encodage

| RATISS | mastermind |
|---|---|
| points | les 4 positions |
| polarités | les 6 couleurs possibles par position |
| couche | les indices (noirs/blancs) donnés par l'adversaire |
| espace des solutions | les codes encore compatibles |
| **gel** | les positions **figées** (même couleur dans tous les codes possibles) |
| **grappes** | les bassins de l'espace des codes |
| **diamètre** | la distance de Hamming maximale entre deux codes possibles |

## Résultat principal : ici, c'est le **diamètre** qui mesure

`60` parties, `393` étapes, corrélations de rang avec les **essais restants** :

| mesure | `ρ` (essais restants) |
|---|---|
| `log₂ \|S\|` — l'information pure | **+0,923** |
| **diamètre** | **+0,820** |
| **gel** | **−0,812** |
| grappes | +0,370 |

**Le diamètre est presque aussi bon que l'information pure** — et c'est une mesure de **forme**,
pas un comptage. Dans cette section, c'est lui qui porte.

## Le détail qui compte : le gel est **tardif**

| `\|S\|` | gel | diamètre | essais restants |
|---|---|---|---|
| 625 | **0,00** | 4 | 8 |
| 256 | **0,00** | 4 | 7 |
| 108 | **0,00** | 4 | 6 |
| 36 | **0,00** | 4 | 5 |
| 14 | **0,00** | 4 | 4 |
| 5 | **0,00** | 4 | 3 |
| 2 | 0,25 | 3 | 2 |
| 1 | **1,00** | 0 | 1 |

> **Le gel ne s'allume qu'à la fin.** Il mesure l'**achèvement** de la déduction, pas sa
> difficulté. Le diamètre, lui, est renseigné **dès le début**.

C'est l'inverse du sudoku, où le gel mesurait tout (`ρ = −0,999`). **La bonne mesure dépend de la
section** — c'est exactement le principe sectionnel.

## Les longueurs de partie

| essais | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| parties | 1 | 1 | 8 | 13 | 28 | 9 |

Moyenne **6,55**. ⚠️ Ce n'est **pas** l'optimum : mon solveur restreint l'essai à `S` (min-max sur
les codes encore possibles), alors que l'algorithme de Knuth autorise **n'importe quel code** et
descend à `5` en pire cas, `4,48` en moyenne. **C'est un solveur glouton, pas optimal.**

## Fichiers

| fichier | rôle |
|---|---|
| `mastermind.py` | moteur : réponse, espace des codes, gel, grappes, diamètre, solveur |
| `mesure.py` | campagne : les mesures prédisent-elles les essais restants ? |
| `resultats/DEMO.txt` | une partie commentée |
| `resultats/MESURE.txt` | la campagne (60 parties, 393 étapes) |

## Ce que la section apporte à la langue

| apport | contenu |
|---|---|
| une **seconde** mesure gagnante | le diamètre, là où le gel échoue |
| la preuve que la mesure **dépend de la section** | gel au sudoku, diamètre au mastermind |
| une mesure de **forme** utile en pratique | le diamètre est calculable sans jouer |

## Ce qui reste à faire

| étape | état |
|---|---|
| solveur optimal (Knuth complet) | ⏳ pour comparer les longueurs |
| validation humaine de la difficulté | ⏳ |
| variantes (5 positions, 8 couleurs) | ⏳ |
