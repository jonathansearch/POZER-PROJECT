# RATISS — la langue

**Auteur de la vision : Jonathan Evina.**

Ce dossier contient **la langue elle-même** : ce qu'elle est, ses briques, ses mouvements, et les
sections de calcul dans lesquelles elle s'applique. Tout le reste du dépôt (dictionnaire, livre,
jeux, labo) **découle** de ce document.

---

## 1. Ce qu'est RATISS

RATISS est une langue pour décrire des **structures liées** — des éléments qui échangent des
valeurs, forment des niveaux, et se reconstruisent.

Elle ne regarde pas seulement des nombres séparés : elle regarde **la façon dont des éléments sont
liés**, comment ils échangent, et comment la structure se recompose. C'est ce qui permet d'observer
un problème **dans son ensemble**.

**Ce n'est pas « contre les mathématiques classiques ».** Graphes, transformations, topologie sont
des outils existants avec lesquels la langue dialogue. L'apport est la **manière de les organiser**
et les **questions** qu'elle leur fait porter.

---

## 2. Le principe sectionnel — et c'est le cœur

> **« Les points dessinés ne sont pas des points universels. Dans une section particulière du
> calcul, ils peuvent être des commandes ou des abscisses sur une droite, et définir un lien
> précis. Leur signification doit être donnée dans cette section ; il ne faut pas la supposer
> identique partout. »**
> — Jonathan Evina

C'est la règle la plus importante du dépôt :

- **un point n'a pas de sens en soi** ;
- **c'est la section de calcul qui lui donne son sens** ;
- **le même dessin peut désigner deux choses différentes selon la section.**

Corollaire, et c'est une faute déjà commise dans ce dépôt : **décrire une section, ce n'est pas
décrire la langue.** Un document qui ne parle que de la section binaire (polarités vrai/faux)
décrit **une spécification sectorielle**, pas RATISS.

Dans le dessin, le **triangle sert de carte** : `A`, `B`, `C` sont des **étiquettes**, pas
nécessairement des villes ni des positions géométriques réelles. La **flèche** représente un
**transfert proposé** ; ce n'est pas automatiquement une rotation géométrique.

---

## 3. Les briques

### A. Le triangle `T`

Trois éléments reliés, chacun portant une valeur. On regarde **ensemble** les éléments, leurs liens
et les valeurs. Le symbole `T` désigne cette petite structure ; **le sens concret de chaque élément
dépend du calcul**.

### B. La rotation simple — une valeur circule

Transférer `2` de `A` vers `B` : `A` perd `2`, `B` gagne `2`. Si `A` valait `5` et `B` valait `1`,
ils valent `3` et `3`. **La somme ne change pas** : on a déplacé une quantité, pas créé de quantité.

**Condition.** Cette règle suppose que les valeurs autorisent l'addition et la soustraction. S'il
est interdit d'avoir une valeur négative, il faut dire **quand un transfert est autorisé**.

**Vérifié :** `2 250` petits transferts avec des entiers, dans les deux sens entre chaque paire de
sommets — la somme des trois valeurs est conservée dans tous ces cas. Ce ne sont pas `2 250`
preuves indépendantes : c'est **une même règle vérifiée sur des cas finis**.

### C. La demi-rotation — un mouvement partiel

Un mouvement partiel, dont **deux peuvent se composer** pour créer une nouvelle structure.
Exemple donné : `2, 2, 2` devenant `1, 1, 1`.

Le dessin des milieux des côtés est une **possibilité pédagogique**, pas une décision sur ce qu'est
exactement la demi-rotation. Restent à préciser : **où le mouvement commence, où il finit, comment
deux mouvements s'assemblent, et comment ils créent des valeurs ou une forme.**

**Précision importante :** diviser toutes les valeurs par `2` et conserver les mêmes valeurs dans
un niveau emboîté sont **deux opérations différentes**. Il faut dire quand utiliser l'une ou
l'autre, plutôt que de les mélanger.

### D. Les hyper-triangles et leurs niveaux

Des structures attachées aux éléments, organisées en **couches**. Dans l'exemple de Jonathan,
chaque pôle `A, B, C, D` possède **six** hyper-triangles. **« Six » est une donnée de l'exemple,
pas une règle générale démontrée.**

Pour rendre l'idée calculable, il faut décrire : ce qu'une couche contient, ce qui différencie les
échelles, et comment passer d'une couche à la suivante. **Le mot « dimension » doit recevoir un
sens précis avant tout calcul.**

### E. L'inversion — retirer une couche

Pour déconstruire la structure, on **retire une couche** et l'on revient au niveau précédent. C'est
une lecture structurelle, pas une simple division.

**Attention pratique :** si l'on efface des informations en créant une couche, on **ne peut pas
toujours** retrouver exactement la structure précédente. Il faut préciser **ce que l'on conserve en
mémoire**. *« Retirer une couche »* et *« annuler exactement une opération »* ne sont pas
automatiquement la même chose.

### F. Le centre `𝟙` — un point de coordination proposé

Un nœud central relié aux structures des pôles, avec une circulation qui les coordonne. C'est une
**hypothèse de travail**. Le symbole `𝟙` est le **nom** du centre : cela ne veut pas dire qu'il est
le nombre `1`, ni qu'il est une identité algébrique.

Dans l'exemple numérique de Jonathan, le reste `1` est associé à ce centre ; **il reste à expliquer
pourquoi cette association serait valable ailleurs**, et comment le centre intervient concrètement
dans le calcul.

---

## 4. Les questions que la langue porte

### Le voyageur

Visiter chaque ville une fois et revenir au départ, au coût le plus bas. Il faut connaître les
distances, ou une règle précise pour les obtenir.

**Le document part d'un contour de `76`, introduit une valeur recherchée de `45`, calcule
`76 − 45 = 31`, retire `1` → `30`, et `6 × 30 / 4 = 45`.** Les opérations sont correctes pour ces
nombres. Ce qu'elles ne montrent pas : comme `45` est **donné au début**, le retrouver à la fin ne
prouve pas que `45` est le meilleur trajet.

**La leçon, et elle est décisive.** Quatre côtés valant `19` donnent un contour de `76`. Mais :

| diagonales | meilleur circuit |
|---|---|
| coûtent `1` | **`40`** |
| coûtent `30` | **`76`** |

> **Un contour de `76`, à lui seul, ne détermine pas le meilleur trajet.** Il manque les
> diagonales.

Même si `76` est la somme des six distances : deux autres exemples de même somme donnent des
minima `20` et `48`. **Dans les deux interprétations, il manque de l'information.**

### Les arbres algébriques

Un programme qui avance en posant des questions ouvre des branches, comme un arbre. Pour comparer
la langue à ce modèle, il faut écrire : les entrées, les calculs permis, ce qu'on compte comme une
étape, et la réponse attendue. **Un centre ou une opération collective n'est pas automatiquement
gratuit : son coût doit être décrit.**

### La parité et `PPA`

Sur un petit chemin, les deux extrémités ont un seul lien, les points du milieu en ont deux. En
comptant les points à nombre **impair** de liens, on obtient les deux extrémités. Dans un graphe
fini non orienté, il y a **toujours un nombre pair** de tels sommets : si l'on connaît une
extrémité, on peut en chercher une autre.

`PPA` est la famille de problèmes liée à cet argument. **L'existence d'une autre extrémité ne dit
pas comment la trouver vite** — surtout quand le graphe est décrit de façon compacte.

### La persistance

Suivre comment des groupes ou des boucles apparaissent et disparaissent quand un seuil change.
**Mais une couche dessinée n'est pas automatiquement un « trou » au sens mathématique** : il faut
définir les objets, les liens, les seuils et ce que l'on mesure **avant** d'appliquer un programme
de persistance.

---

## 5. Les sections de calcul

**C'est ce tableau qui décrit la langue entière.** Chaque ligne est une section : elle dit **ce que
sont les points** dans cette section, ce qui y a été calculé, et son statut.

| section | ce que sont les points | ce qui y a été calculé | statut |
|---|---|---|---|
| **binaire / couche** | polarités (vrai/faux) | triangles = contraintes, espace des solutions, gel, grappes, les deux bords | `[CALCULÉ]` — et les invariants de difficulté sont `[RÉFUTÉ]` |
| **quantités** | valeurs additives | transferts (somme conservée), pgcd, demi-rotation | `[CALCULÉ]` — `2 250` transferts |
| **géométrie** | polygones exacts, remplissage, indice | remplissage, indice, unités, graphe multiplicatif | `[CALCULÉ]` |
| **topologie** | sommets de complexes | persistance, `β₀ β₁ β₂`, Euler, contractilité | `[CALCULÉ]` |
| **coût** | villes, distances | le voyageur à 4 villes, les trois circuits exacts | `[CALCULÉ]` — **la méthode ne résout pas** |
| **multiplication / rotation** | chiffres, axes, retenue | la table tourne de 45°, les anti-diagonales sont les axes, **`𝟙` = la retenue** ; la valeur est conservée | `[CALCULÉ]` — `47 × 83` démonté, jusqu'à 512 chiffres |
| **jeux** | candidats d'une grille | sudoku : le **gel** mesure la difficulté (`ρ = −0,999`) ; **P vs NP = lire (27) vs fermer (0 → 142)** — voir `jeux/p-vs-np-sudoku/` | `[CALCULÉ]` |

**Ce que le tableau montre :** les jeux sont **une ligne sur six**. La section binaire est **une
ligne sur six**. **La langue est plus large que chacune.**

---

## 5 bis. Le moteur

`langue/moteur.py` implémente **les objets eux-mêmes** — pas un encodage :

| objet | dans le moteur |
|---|---|
| `T` | trois pôles, chacun portant une valeur |
| **transfert** | `T.transfert(i, j, q)` — la somme est conservée, vérifiée par assertion |
| **demi-rotation** | `T.demi_rotation(mode)` — trois candidats, et **l'exemple 2,2,2 → 1,1,1 tranche** |
| **hyper-triangle** | `HyperTriangle(pole, niveau, valeurs)` |
| **couche / inversion** | `Couche.inversion()` — rend aussi **ce qui a été perdu** |
| **centre `𝟙`** | `Centre.recoit(valeur)` |

**Deux résultats du moteur, à retenir :**

1. **L'exemple `2,2,2 → 1,1,1` élimine deux des trois candidats.** Seule la **moitié** le reproduit.
   Ce n'est plus `[OUVERT]` : **sa propre donnée tranche.**
2. **Mais une tension apparaît** : deux moitiés donnent des **quarts**, donc on ne revient jamais
   aux entiers — alors que Jonathan dit que deux demi-rotations composent une **nouvelle
   structure**. **Soit la demi-rotation n'est pas la moitié, soit la composition n'est pas deux
   moitiés à la suite.** La tension est précise, et elle est ouverte.

## 6. Les règles de travail

Reprises de la feuille de route de Jonathan :

1. **Garder la vision comme source.** Ne pas remplacer le sens de ses mots par une définition
   inventée sans l'avertir.
2. **Choisir un seul petit exemple**, préciser la section, les commandes, les liens, les valeurs.
3. **Décrire les opérations une par une** : entrées, ce qu'elles modifient, conditions, sortie.
   Séparer **transfert**, **demi-rotation**, **ajout de niveau**, **retrait de niveau**.
4. **Dessiner avant de généraliser**, puis demander validation.
5. **Ne revendiquer ni preuve générale ni lien `PPA` complet** sans réduction et conditions.
6. **Garder les tests qui échouent**, enrichir le dictionnaire, demander validation quand le sens
   de la vision doit être choisi.

---

## 7. Ce qui est ouvert

| question | état |
|---|---|
| où commence et où finit une demi-rotation | **partiellement tranché** : l'exemple `2,2,2 → 1,1,1` impose la **moitié** |
| comment deux demi-rotations se composent | **ouvert** — et en tension avec la moitié (deux moitiés font des quarts) |
| ce qu'une couche contient, ce qui distingue les échelles | **ouvert** |
| ce que l'on conserve en mémoire quand on retire une couche | **ouvert** |
| ce que `𝟙` fait concrètement dans le calcul | **tranché dans la section multiplication** : `𝟙` **est la retenue** (le reste de `÷ 10`), il ne se distribue pas dans son axe, il change d'axe — voir `labo/RATISS-LABO-42/` |
| la règle qui associe les hyper-triangles aux distances du voyageur | **ouvert** — c'est le premier objectif concret |
| le sens précis du mot « dimension » | **ouvert** |
