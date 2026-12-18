# RATISS

**Une langue mathématique pour les couches de contraintes — et ce qu'elle produit.**

---

## Qu'est-ce que RATISS ?

Une langue qui décrit les systèmes de contraintes avec des objets simples :

| objet | définition |
|---|---|
| **point** | une variable à deux polarités |
| **triangle** | une contrainte sur trois points |
| **couche** | une famille de triangles |
| **épaisseur** `δ = m/n` | le seul paramètre |
| **transfert** | retourner la polarité d'un point |
| **gel** | les points forcés, quelle que soit la solution |
| **grappe** | un bassin de l'espace des solutions |
| **deux bords** | l'impossibilité, et la viscosité |

> **La langue ne résout pas. Elle situe.** Elle dit où un problème se trouve par rapport à ses
> bords, ce qui est forcé, et ce qui reste à chercher.

---

## L'arborescence

```text
ratiss/
├── dictionnaire/     le grand dictionnaire — 13 livres, ~3 000 lignes
├── livre/            le livre de recherche — 38 campagnes, ~19 000 lignes
├── jeux/             une niche = un dossier ; chaque jeu a son code séparé
│   └── sudoku/       générateur à difficulté mesurée (premier jeu)
└── labo/             l'archive des campagnes (protocoles, résultats, fiches)
```

### `dictionnaire/`

`RATISS-GRAND-DICTIONNAIRE.md` — **le document à lire en premier**.

13 livres, 167 sections, 60 définitions, 16 études de cas, 20 exercices corrigés. Chaque entrée
porte une **étiquette de statut** :

| étiquette | sens |
|---|---|
| `[DÉFINITION]` | un mot posé |
| `[DÉMONTRÉ]` | preuve écrite |
| `[CALCULÉ]` | mesuré, reproductible |
| `[CONJECTURE]` | probable, non prouvé |
| `[RÉFUTÉ]` | faux, erreur conservée |
| `[RÉTRACTÉ]` | annoncé puis démenti |

**Règle du livre : aucune phrase sans étiquette.**

### `livre/`

`RATISS-LANGAGE-GRAND-LIVRE.md` — le journal de recherche complet : 38 campagnes, leurs protocoles,
leurs échecs conservés, et les réfutations. C'est la **mémoire** du projet, pas son mode d'emploi.

### `jeux/`

Chaque **niche** a son dossier. Chaque jeu a **son propre code**, sans dépendance entre jeux.

Voir `jeux/README.md` pour l'index et la convention d'ajout.

### `labo/`

L'archive brute : 36 dossiers de campagne (`RATISS-LABO-03` … `-41`), avec le protocole, les
empreintes `sha256`, les résultats et les fiches. Tout est rejouable.

---

## L'état du projet, sans embellissement

| objet | statut |
|---|---|
| lemme de comptage | `[DÉMONTRÉ]` |
| contractilité du complexe quasi plein | `[DÉMONTRÉ]` |
| registre de compression `ρ` | `[CALCULÉ]` |
| parité et coût | `[CALCULÉ]` |
| **les deux bords** | `[CALCULÉ]` — deux protocoles |
| catalogue, absence de grain | `[CALCULÉ]` |
| **le pont `W ≤ 2^k`** | **`[RÉFUTÉ]`** |
| tout invariant de difficulté | `[RÉFUTÉ]` |

**Le pont est faux** : un arbre à 4 feuilles peut avoir `C(n,2)` composantes. C'est un théorème
négatif, avec un contre-exemple de trois lignes (voir `dictionnaire/`, Livre IV.1).

---

## Ce qui marche déjà

### Sudoku — `jeux/sudoku/`

Un sudoku est **une couche**. Le **gel** — les cellules forcées sans recherche — mesure la
difficulté :

| résultat | valeur |
|---|---|
| corrélation gel ↔ difficulté | **`ρ = −0,999`** |
| `gel = 1,000` | **0** branchement (résolu par propagation) |
| `gel ≈ 0,40` | 6 branchements et plus |
| **nombre d'indices** | **ne prédit rien** (24,2 vs 24,5) |

> **La mesure utilisée partout est la mauvaise. La bonne est gratuite.**

---

## Démarrage rapide

```bash
cd jeux/sudoku
python3 sudoku.py            # une grille + un puzzle généré
python3 mesure.py 120        # campagne : le gel suit-il la difficulté ?
python3 distribution.py 150  # où sont les puzzles durs ?
```

---

## Licence et paternité

Travail de **Jonathan Evina** — RATISS Labs.
La langue, les objets (point, polarité, triangle, couche, épaisseur, transfert, gel, grappes, les
deux bords) et le dictionnaire sont de lui. Les campagnes de calcul et les réfutations sont dans
`labo/` et `livre/`.
