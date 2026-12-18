# ratiss-puzzles

**Générateur de sudokus à difficulté mesurée — moteur : la langue RATISS.**

---

## Ce que c'est

Un puzzle de sudoku est **une couche** au sens de RATISS :

| RATISS | sudoku |
|---|---|
| point | un candidat (cellule, valeur) — 729 en tout |
| triangle | une contrainte (ligne, colonne, bloc, unicité) |
| **gel** | les cellules forcées **sans recherche** |
| transfert | changer un candidat |
| bord d'impossibilité | grille contradictoire |
| **bord de viscosité** | la zone où la recherche devient nécessaire |

## Les deux résultats

**① Le gel prédit la difficulté : `ρ = −0,999`** (corrélation de rang sur 120 puzzles).

| gel | branchements nécessaires |
|---|---|
| 1,000 | **0** (résolu par propagation seule) |
| ≈ 0,55 | 1 |
| ≈ 0,45 | 3 – 5 |
| ≈ 0,40 | 6 et plus |

**② Le nombre d'indices ne prédit rien.** Sur 150 puzzles minimaux : `24,2` indices pour les
faciles, `24,5` pour les durs. **Constant.** C'est pourtant la mesure utilisée partout.

> **La bonne mesure est le gel, et elle est gratuite : elle se calcule sans résoudre.**

## La distribution de difficulté

150 puzzles minimaux, tous à solution unique :

| branchements | nombre | % | gel moyen |
|---|---|---|---|
| 0 | 62 | 41,3 % | 1,000 |
| 1 | 23 | 15,3 % | 0,549 |
| 2 | 16 | 10,7 % | 0,489 |
| 3 | 13 | 8,7 % | 0,455 |
| 4 – 18 | 36 | 24,0 % | ≈ 0,40 |

**41 % des puzzles minimaux sont triviaux** (résolus par propagation seule). Les puzzles durs
existent — `32,7 %` ont au moins `3` branchements — mais ils sont **rares**, et **on ne les
reconnaît pas au nombre d'indices**.

C'est exactement la « viscosité » : les puzzles durs sont **près du bord**, et le bord est étroit.

## Utilisation

```bash
python3 sudoku.py          # une grille complète + un puzzle généré
python3 mesure.py 120      # campagne : gel vs difficulté
python3 distribution.py 150  # distribution de difficulté des puzzles minimaux
python3 genere_cible.py    # démonstration du générateur à cible
```

## Ce qui reste à faire

| étape | état |
|---|---|
| encoder le sudoku en couche | ✅ |
| compter les solutions (unicité) | ✅ |
| mesurer le gel | ✅ |
| vérifier que le gel suit la difficulté | ✅ `ρ = −0,999` |
| **générer à difficulté cible** | ⚠️ partiel — il faut **chercher** un puzzle dur, pas le creuser |
| valider contre des humains | ⏳ à faire |

## La prochaine étape concrète

Le générateur à cible doit **tirer beaucoup de puzzles minimaux et garder ceux de la bonne
bande** — puisque les durs sont rares (`32,7 %`) et ne se distinguent pas par les indices.

C'est un problème de **rejet**, pas de construction. Et c'est exactement le régime de viscosité :
*il faut chercher, et chercher coûte.*
