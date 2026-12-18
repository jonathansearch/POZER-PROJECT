# RATISS

**Une langue pour décrire des structures liées — et ce qu'elle produit dans chaque section.**

**Auteur de la vision : Jonathan Evina.**

---

## Ce qu'est RATISS

Une langue pour décrire des **structures liées** : des éléments qui échangent des valeurs, forment
des niveaux, et se reconstruisent. Elle ne regarde pas des nombres séparés — elle regarde **la
façon dont des éléments sont liés**, et ce que la structure permet de voir d'un problème **dans son
ensemble**.

Graphes, transformations, topologie sont des outils existants avec lesquels la langue **dialogue**.
L'apport n'est pas de les remplacer : c'est la **manière de les organiser**, et les **questions**
qu'elle leur fait porter.

## Le principe sectionnel — la règle la plus importante

> **« Les points dessinés ne sont pas des points universels. Dans une section particulière du
> calcul, ils peuvent être des commandes ou des abscisses sur une droite, et définir un lien
> précis. Leur signification doit être donnée dans cette section. »**
> — Jonathan Evina

**Un point n'a pas de sens en soi : c'est la section de calcul qui le lui donne.**

Conséquence directe, et c'est une faute déjà commise dans ce dépôt : **décrire une section, ce
n'est pas décrire la langue.** Un document qui ne parle que de la section binaire (vrai/faux)
produit une **spécification sectorielle**, pas RATISS.

## Les sections de calcul

| section | ce que sont les points | ce qui y a été calculé | statut |
|---|---|---|---|
| **binaire / couche** | polarités (vrai/faux) | triangles = contraintes, espace des solutions, gel, grappes, **les deux bords** | `[CALCULÉ]` ; les invariants de difficulté sont `[RÉFUTÉ]` |
| **quantités** | valeurs additives | transferts (somme conservée), pgcd, demi-rotation | `[CALCULÉ]` — `2 250` transferts |
| **géométrie** | polygones exacts | remplissage, indice, unités, graphe multiplicatif | `[CALCULÉ]` |
| **topologie** | sommets de complexes | persistance, `β₀ β₁ β₂`, Euler, contractilité | `[CALCULÉ]` |
| **coût** | villes, distances | le voyageur à 4 villes, les trois circuits exacts | `[CALCULÉ]` — **la méthode ne résout pas** |
| **jeux** | candidats, positions, cellules | sudoku (`gel`, `ρ = −0,999`) · mastermind (`diamètre`, `ρ = +0,820`) · kakuro (unicité ⟺ gel total) · **P vs NP** (lire 27 vs fermer 0→142) | `[CALCULÉ]` |

> **Les jeux sont une ligne sur six. La section binaire est une ligne sur six. La langue est plus
> large que chacune.**

## L'arborescence

```text
ratiss/
├── langue/           LA LANGUE — ce qu'elle est, ses briques, ses sections
│   ├── README.md             la spécification totale
│   └── VISION-ROTATIONNELLE.md   le document de Jonathan, verbatim
├── dictionnaire/     le dictionnaire, rangé par concept (13 livres)
├── livre/            le livre de recherche (38 campagnes)
├── jeux/             LA SECTION JEUX — un jeu = un dossier, code autonome
│   └── sudoku/
└── labo/             l'archive des campagnes (protocoles, résultats, fiches)
```

### `langue/` — à lire en premier

La langue elle-même. Ses **briques** :

| brique | ce qu'elle fait |
|---|---|
| **le triangle `T`** | trois éléments reliés, chacun portant une valeur |
| **la rotation simple** | une valeur circule ; **la somme ne change pas** |
| **la demi-rotation** | un mouvement partiel ; deux peuvent se composer |
| **les hyper-triangles** | des structures en couches, attachées aux éléments |
| **l'inversion** | retirer une couche pour déconstruire |
| **le centre `𝟙`** | un nœud de coordination proposé (hypothèse de travail) |

Et ses **questions** : le voyageur, les arbres algébriques, la parité et `PPA`, la persistance.

### `dictionnaire/`

`RATISS-GRAND-DICTIONNAIRE.md` — 13 livres, 167 sections, 60 définitions, 16 études de cas,
20 exercices corrigés. Chaque entrée porte une **étiquette de statut** :

| étiquette | sens |
|---|---|
| `[DÉFINITION]` | un mot posé |
| `[DÉMONTRÉ]` | preuve écrite |
| `[CALCULÉ]` | mesuré, reproductible |
| `[CONJECTURE]` | probable, non prouvé |
| `[RÉFUTÉ]` | faux, erreur conservée |
| `[RÉTRACTÉ]` | annoncé puis démenti |

### `livre/`

Le journal de recherche : 38 campagnes, leurs protocoles, leurs échecs conservés, leurs
réfutations. **La mémoire du projet**, pas son mode d'emploi.

### `jeux/` — une section

Chaque jeu a son dossier et son code autonome. Voir `jeux/README.md`.

### `labo/`

L'archive brute : 36 dossiers de campagne, avec empreintes `sha256`, résultats et fiches.

## L'état, sans embellissement

| objet | statut |
|---|---|
| lemme de comptage | `[DÉMONTRÉ]` |
| contractilité du complexe quasi plein | `[DÉMONTRÉ]` |
| registre de compression `ρ` | `[CALCULÉ]` |
| parité et coût | `[CALCULÉ]` |
| **les deux bords** | `[CALCULÉ]` — deux protocoles |
| **le gel mesure la difficulté (sudoku)** | `[CALCULÉ]` — `ρ = −0,999` |
| **le diamètre mesure la difficulté (mastermind)** | `[CALCULÉ]` — `ρ = +0,820` |
| **la bonne mesure dépend de la section** | `[CALCULÉ]` — 3 jeux, 3 réponses |
| **MUS ≈ 4 règles** (règles métier) | `[CALCULÉ]` — la contradiction est locale |
| **`P(conflit) = 1 − (1/V)^(R−1)`** (dépendances) | `[CALCULÉ]` — formule vérifiée |
| **2 952×** moins de tests (`t-wise`) | `[CALCULÉ]` |
| **le pont `W ≤ 2^k`** | **`[RÉFUTÉ]`** |
| tout invariant de difficulté de la section binaire | `[RÉFUTÉ]` |

## Ce qui reste ouvert, et c'est le cœur

| question | état |
|---|---|
| où commence et où finit une demi-rotation | **ouvert** |
| comment deux demi-rotations se composent | **ouvert** |
| ce qu'une couche contient ; ce que « dimension » veut dire | **ouvert** |
| ce qu'on conserve en mémoire quand on retire une couche | **ouvert** |
| ce que `𝟙` fait concrètement dans le calcul | **ouvert** |
| **la règle qui associe les hyper-triangles aux distances du voyageur** | **ouvert — premier objectif** |

## Démarrage rapide

```bash
# rejouer TOUT le depot, en une commande
python3 verifier.py

# lire la langue
cat langue/README.md

# une section
cd jeux/sudoku && python3 sudoku.py
cd applications/regles-metier && python3 base_iam.py
```

`verifier.py` lance chaque module du dépôt et rapporte les échecs. **C'est la garantie que le
dépôt est rejouable**, pas seulement rangé.

---

**Licence et paternité.** La vision, les objets (point, polarité, triangle, couche, transfert,
demi-rotation, hyper-triangles, centre `𝟙`, les deux bords) et le principe sectionnel sont de
**Jonathan Evina** — RATISS Labs. Les campagnes de calcul, les mesures et les réfutations sont
dans `labo/` et `livre/`.
