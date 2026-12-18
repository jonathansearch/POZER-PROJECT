# RATISS — la section SUDOKU : P vs NP

**Auteur de la vision : Jonathan Evina.**
Code : `jeux/p-vs-np-sudoku/p_vs_np.py` — objets de `langue/moteur.py`, aucun encodage binaire.

Lancer : `python3 jeux/p-vs-np-sudoku/p_vs_np.py`

---

## 1. Ce que la langue voit dans une grille

Une cellule de sudoku est **un point sans valeur propre**. Seule, elle n'a pas de sens : elle
pourrait valoir 1, 4 ou 7, cela ne veut rien dire.

Elle reçoit son sens de **trois sections** :

- sa **ligne**,
- sa **colonne**,
- son **bloc**.

Ces trois pôles forment **un `T`**. Et la cellule est **le centre `𝟙` de son `T`** — le point de
coordination que les trois sections entourent.

C'est le principe sectionnel, appliqué tel quel :

> **le même point, selon la section, ne dit pas la même chose.**
> Ici la section n'est pas choisie : elle est **donnée** par la position. Chaque cellule porte
> exactement trois sections, jamais deux, jamais quatre.

```
cellule (0, 2)  ->  T(L1=6, C3=8, B1=4)   somme=18
                    candidats : 1, 2, 4
```

La cellule ne « sait » pas qu'elle vaut 4 : **ce sont ses trois pôles qui l'excluent des autres
valeurs.** Le sens vient d'eux.

## 2. Le transfert : la masse 243

Chaque pôle porte une **valeur** : le nombre de cellules encore vides dans cette section.

Placer une valeur, c'est un **transfert** :

- chaque pôle de la cellule perd `1`,
- le **centre `𝟙` reçoit `1`** (trois fois, un par pôle).

> **La masse `3 × 81 = 243` est conservée.** Vérifiée par assertion à **chaque** placement, et à
> chaque inversion.

C'est le même transfert que la section *quantités* : **on déplace une quantité, on n'en crée pas.**
Rien n'apparaît, rien ne disparaît : ce qui n'est plus « à décider » est « décidé », et le compte
total ne bouge pas.

## 3. Lire et fermer — les deux verbes

La langue a deux verbes, et **tout P vs NP tient dans leur différence**.

### LIRE — c'est vérifier

On lit les **27 sections** d'une grille complète, et l'on regarde si chacune contient les neuf
valeurs une fois.

> **27 lectures. Toujours. Quelle que soit la grille.**

C'est indépendant du nombre d'indices, de la difficulté, de l'ordre des cellules. La lecture ne
« cherche » rien : elle constate.

### FERMER — c'est trouver

On ne peut pas lire une grille vide : il n'y a rien à lire. Il faut **fermer** les sections, et il
y a deux façons de fermer :

| façon | ce que c'est | prix |
|---|---|---|
| **gel** | la lecture ferme toute seule (un seul candidat possible) | **gratuit** |
| **branchement** | la lecture ne ferme pas : il faut **choisir** | **une couche** |

> **La frontière, dans la langue : une grille est « P » quand le gel la ferme entièrement.
> Elle est « NP » dès qu'un branchement est nécessaire.**

Ce n'est pas une définition de la théorie de la complexité. C'est **ce que la langue peut dire
d'une grille donnée**, et c'est mesurable.

## 4. Le gel, en détail

Le gel est une **lecture**, pas une devinette. Deux cas :

- **candidat unique** : parmi ses neuf valeurs, une seule n'est exclue par aucune des trois
  sections. La cellule est fermée.
- **candidat caché** : dans une section, une valeur ne peut aller que dans **une** cellule. Cette
  cellule est fermée.

Les deux sont des **lectures de sections**. Aucun des deux ne choisit.

## 5. La couche et l'inversion — la question de Jonathan, tranchée ici

Chaque **branchement** ouvre **une couche** : on suppose une valeur, on continue.

Pour revenir en arrière, il faut **inverser**. Et c'est là que la langue avait posé la bonne
question :

> « si l'on efface des informations en créant une couche, on ne peut pas toujours retrouver
> exactement la structure précédente. Il faut préciser **ce que l'on conserve en mémoire**. »

**Réponse concrète, mesurée :**

```
cellules fermées : 30 -> 31 (couche posée) -> 30 (inversée)
masse : 243 puis 243  (toujours 243)

si l'on efface la trace, annuler() rend : False
```

La couche **doit** retenir **quels candidats ont été retirés** et **quels masques de section ont
changé**. Sans cette trace, l'inversion n'est pas « approximative » : elle est **impossible**.

C'est exactement ce que Jonathan demandait de préciser. **La réponse est : la trace.**

## 6. La mesure

`python3 jeux/p-vs-np-sudoku/p_vs_np.py`

| grille | indices | **LECTURE** | gels | trouver 1 | **prouver unique** | solutions |
|---|---|---|---|---|---|---|
| facile | 30 | **27** | 51 | 0 | **0** | 1 |
| moyen | 28 | **27** | 53 | 0 | **0** | 1 |
| AI Escargot | 23 | **27** | 140 | 10 | **142** | 1 |
| 17 indices | 17 | **27** | 64 | 0 | **0** | 1 |
| vide | 0 | **27** | 34 | 47 | — | `6,67 × 10²¹` * |

\* nombre de grilles complètes 9×9 : résultat connu, **non calculé ici**.

## 7. Les trois leçons

### 1. Le prix de la lecture ne bouge pas

**27, sur les cinq grilles.** Facile ou impossible, c'est le même prix. C'est ce que « vérifier »
veut dire : on constate, on ne cherche pas.

### 2. Le nombre d'indices ne prédit pas le prix

**17 indices → 0 branchement. 23 indices → 10 branchements (et 142 pour prouver l'unicité).**

Une grille plus **remplie** n'est pas plus **facile**. Ce qui coûte, c'est **la fermeture**, pas le
nombre de trous. C'est la même leçon que la mesure `ρ(indices, branchements) = −0,111` du jeu
logigramme : **les indices ne prédisent rien.**

### 3. Trouver une solution n'est pas prouver qu'il n'y en a qu'une

- **trouver 1** sur AI Escargot : **10** branchements.
- **prouver unique** sur la même grille : **142** branchements.

Le même puzzle, le même solveur, **quatorze fois plus cher** pour la preuve. Et sur la grille vide,
trouver une solution coûte **47** choix, alors que les énumérer toutes est **hors de portée**.

> **C'est ça, l'asymétrie : lire ne dépend pas du problème ; fermer, si. Et fermer *tout* coûte
> infiniment plus que fermer *une branche*.**

## 8. Ce que ceci ne prouve pas

Il faut le dire nettement, c'est la règle 5 de la feuille de route.

- **Ce n'est pas une preuve que `P ≠ NP`.** C'est une mesure sur **cinq grilles**.
- **Ce n'est pas une réduction.** On ne montre pas que le sudoku est NP-complet ; c'est un résultat
  connu, mais **il n'est pas démontré ici**.
- **« 27 lectures » est constant pour un 9×9.** Pour une grille `n² × n²`, il y a `3n²` sections :
  la lecture est `O(n²)`, pas constante. Ce qui est constant, c'est **qu'elle ne dépend pas du
  contenu**.
- **Le nombre de branchements dépend de l'ordre des choix.** Un autre ordre (autre heuristique)
  donnerait d'autres nombres. Ce qui ne dépend pas de l'ordre, c'est **la lecture**.

## 9. Ce qui reste ouvert

| question | état |
|---|---|
| quel ordre de branchement est le meilleur | **ouvert** — le coût mesuré dépend de l'heuristique |
| une règle qui dirait « cette grille est P » **sans essayer** | **ouvert** — ce serait la vraie question |
| le lien avec `PPA` | **ouvert** — la langue interdit de le revendiquer sans réduction |
| ce que le centre `𝟙` fait **au-delà** de recevoir la masse | **ouvert** — il compte, mais on ne sait pas encore s'il *décide* |
