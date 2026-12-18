# LE GRAND DICTIONNAIRE RATISS

## Mathématiques de la couche — dictionnaire complet

**RATISS Labs · édition du 16 décembre 2026**

---

### Avertissement au lecteur

Ce livre contient **deux dictionnaires**.

- Le **Livre I** est le *petit dictionnaire* : neuf chapitres, quarante-six entrées, sept études
  de cas. C'est l'introduction — celui qu'on lit d'abord, et qui suffit pour comprendre la langue.
- Les **Livres II à XIII** sont le *grand dictionnaire* : tout ce que le programme a produit,
  rangé par concept. Objets étendus, mesures étendues, énoncés avec leur portée exacte, registre
  des réfutations, études de cas supplémentaires, méthode complète, liens transdisciplinaires,
  glossaire bilingue, exercices, index, registre des campagnes, et ce qui reste ouvert.

**Une seule règle, valable pour les deux :** *aucune phrase sans étiquette.*

| étiquette | ce qu'elle veut dire |
|---|---|
| `[DÉFINITION]` | un mot posé ; rien à prouver |
| `[DÉMONTRÉ]` | preuve écrite, courte, vérifiable |
| `[CALCULÉ]` | mesuré par un programme reproductible, avec ses contrôles |
| `[CONJECTURE]` | très probable, vérifié sur des milliers de cas, non prouvé |
| `[RÉFUTÉ]` | c'était faux ; l'erreur est conservée |
| `[RÉTRACTÉ]` | annoncé puis démenti par une mesure ultérieure |

**Conventions :** `n` points, `m` triangles, `δ = m/n` l'épaisseur. Une polarité est notée `1`/`0`.
Le cube est `{0,1}ⁿ`. Une **couche** est une famille de triangles.

**Le contenu, en chiffres :** près de `3 000` lignes · `13` livres · `167` sections · `60` définitions ·
plus de `110` étiquettes de statut · `16` études de cas · `20` exercices corrigés.

**Les treize livres :**

| livre | contenu |
|---|---|
| **I** | **le petit dictionnaire** — 9 chapitres, l'introduction |
| II | les objets étendus — 20 entrées |
| III | les mesures étendues — 13 entrées |
| IV | les énoncés — 14, avec portée exacte |
| V | le registre des réfutations — 18, et les 9 fautes d'instrument |
| VI | 9 études de cas supplémentaires |
| VII | la méthode complète — 9 règles |
| VIII | les liens transdisciplinaires — 10 ponts |
| IX | le glossaire bilingue RATISS ↔ standard — 45 termes |
| X | 20 exercices corrigés |
| XI | parcours de lecture, index général, colophon |
| XII | le registre des 33 campagnes |
| XIII | ce qui reste ouvert — 5 questions |

---

# LIVRE I — LE PETIT DICTIONNAIRE

*Neuf chapitres. C'est l'introduction : celui qu'on lit d'abord.*

---

### Comment lire ce livre

Ce livre n'est pas un journal de recherche. C'est un **dictionnaire** : chaque notion y est
définie avant d'être utilisée, illustrée par un cas qu'on peut vérifier à la main, et étiquetée
par son **statut**.

**Les cinq étiquettes, et elles sont le cœur du livre :**

| étiquette | ce qu'elle veut dire |
|---|---|
| `[DÉFINITION]` | c'est un mot que nous posons ; il n'y a rien à prouver |
| `[DÉMONTRÉ]` | il existe une preuve écrite, courte, vérifiable |
| `[CALCULÉ]` | c'est mesuré par un programme reproductible, avec ses contrôles |
| `[CONJECTURE]` | c'est très probable, vérifié sur des milliers de cas, mais non prouvé |
| `[RÉFUTÉ]` | c'était faux ; l'erreur est conservée pour qu'on ne la refasse pas |

**Une règle du livre :** *aucune affirmation sans étiquette.* Si tu lis une phrase sans étiquette,
c'est une erreur d'impression.

**Les conventions :** `n` est le nombre de points, `m` le nombre de triangles, `δ = m/n`
l'épaisseur. Un point prend une **polarité** (vrai/faux), notée `1`/`0`.

---

## CHAPITRE 1 — LES OBJETS

## 1.1 — Le point

**Définition.** Un **point** est un objet qui ne peut prendre que deux polarités. On le note
`x₁, …, xₙ`. L'ensemble des polarités d'une couche est un point du cube `{0,1}ⁿ`.

**Dans la langue.** Le point est l'atome de la couche. Il n'a pas d'épaisseur, pas de position
géométrique : il n'a qu'une polarité.

**Exemple.** Trois points `x₁, x₂, x₃`. Une polarité possible est `(1,0,1)` : `x₁` vrai, `x₂` faux,
`x₃` vrai.

**Statut.** `[DÉFINITION]`

**Voir aussi.** 1.2 (polarité), 1.4 (couche).

---

## 1.2 — La polarité

**Définition.** La **polarité** d'un point est sa valeur : `1` (vrai) ou `0` (faux). Une
**affectation** est un choix de polarité pour tous les points.

**Dans la langue.** Retourner la polarité d'un point, c'est le geste élémentaire de la langue :
voir 2.1 (transfert).

**Exemple.** Sur `n = 2`, il y a `2² = 4` affectations : `00, 01, 10, 11`.

**Statut.** `[DÉFINITION]`

---

## 1.3 — Le triangle

**Définition.** Un **triangle** est un ensemble de trois points, chacun muni d'une polarité
exigée. Un triangle est **calmé** par une affectation si au moins un de ses trois points prend la
polarité exigée.

**Dans la langue.** Le triangle est la contrainte élémentaire. Trois points, trois exigences, et
il suffit qu'une seule soit tenue.

**Exemple.** Le triangle `T = {x₁=1, x₂=0, x₃=1}` est calme par `(1,0,0)` (car `x₁=1` ✓) et par
`(0,1,1)` (car `x₃=1` ✓). Il n'est **pas** calme par `(0,1,0)` (les trois exigences sont
violées).

**Note.** C'est ce qu'on appelle ailleurs une « clause de trois littéraux ». Le mot *triangle* est
préférable ici parce qu'il porte la structure : trois sommets, pas de hiérarchie entre eux.

**Statut.** `[DÉFINITION]`

**Voir aussi.** 1.4 (couche), 1.5 (épaisseur).

---

## 1.4 — La couche

**Définition.** Une **couche** est une famille finie de triangles sur un même ensemble de points.
Une affectation **calme la couche** si elle calme **tous** ses triangles.

**Dans la langue.** La couche est l'objet d'étude. C'est un empilement de triangles, et la question
est toujours : *peut-on calmer la couche d'un seul coup ?*

**Exemple.** `n = 2`, un seul triangle `{x₁=1, x₂=1}`. Les affectations qui calment la couche sont
`10`, `01`, `11` — trois sur quatre.

**Statut.** `[DÉFINITION]`

**Voir aussi.** 1.5 (épaisseur), 3.1 (espace des solutions).

---

## 1.5 — L'épaisseur

**Définition.** L'**épaisseur** d'une couche est `δ = m/n`, où `m` est le nombre de triangles et
`n` le nombre de points.

**Dans la langue.** C'est **le** paramètre. Toute la phénoménologie du livre est une fonction de
l'épaisseur : trop mince, la couche est molle ; trop épaisse, elle est impossible ; entre les deux,
elle est visqueuse.

**Exemple.** `n = 20`, `m = 88` → `δ = 4,4` : c'est le voisinage du bord (voir 4.1).

**Attention.** L'épaisseur est un rapport, pas un nombre de triangles. Deux couches de même
épaisseur mais de tailles différentes ne se comportent pas pareil : voir 4.4 (le bord recule).

**Statut.** `[DÉFINITION]`

---

## 1.6 — L'occurrence

**Définition.** L'**occurrence** d'un point est le nombre de triangles qui le contiennent.

**Dans la langue.** Un point à forte occurrence est très sollicité ; un point à occurrence `1`
est un **point de bord** de la couche.

**Exemple.** Couche `{x₁=1,x₂=0,x₃=1}`, `{x₁=0,x₂=1,x₃=1}` : `x₁` a occurrence `2`, `x₃` aussi,
`x₂` aussi. Tous à `2`.

**Statut.** `[DÉFINITION]` — et **`[RÉFUTÉ]` comme prédicteur** : voir 6.3.

---

## CHAPITRE 2 — LES GESTES

## 2.1 — Le transfert

**Définition.** Un **transfert** est le retournement de la polarité d'**un** point.

**Dans la langue.** C'est le geste élémentaire de la recherche. Une suite de transferts est une
**course**. Le nombre de transferts pour calmer une couche est son **temps de relaxation** (3.6).

**Exemple.** De `(1,0,1)`, un transfert sur `x₂` donne `(1,1,1)`.

**Note importante.** Un transfert ne dépend pas de la couche : c'est un geste pur. Ce que la
couche fait, c'est **résister** à certains transferts.

**Statut.** `[DÉFINITION]`

**Voir aussi.** 3.6 (temps de relaxation), 4.2 (les deux bords).

---

## 2.2 — La course

**Définition.** Une **course** est une suite de transferts, chacun choisi en fonction de la couche
courante. Elle **aboutit** si elle atteint une affectation qui calme la couche.

**Dans la langue.** C'est la recherche en train de se faire. Le temps de la course est le nombre
de transferts.

**Exemple.** Sur la couche `{x₁=1,x₂=1}` et le départ `(0,0)`, une course intelligente : transférer
`x₁` → `(1,0)` calme ✓. Temps : `1`.

**Statut.** `[DÉFINITION]`

---

## 2.3 — La réduction (demi-rotation)

**Définition.** La **réduction** d'une couche consiste à fixer les points **forcés** : un point
dont tous les triangles restants exigent la même polarité. On retire ensuite les triangles calmés
et l'on recommence.

**Dans la langue.** C'est la **demi-rotation** : on ne tourne pas la couche entière, on la replie
sur les points qui ne peuvent pas bouger. Ce geste **calcule du gel gratuitement** (3.5).

**Exemple.** Couche `{x₁=1,x₂=1,x₃=0}` et `{x₁=1,x₂=0,x₃=1}` : `x₁` est exigé à `1` dans les
deux triangles, donc `x₁ = 1` est forcé. On fixe, on retire, il reste `{x₂=1,x₃=0}` et
`{x₂=0,x₃=1}` : plus rien de forcé.

**Statut.** `[DÉFINITION]` — c'est la « propagation unitaire » des solveurs.

**Attention.** Un point **pur** (dont la polarité n'apparaît que d'un côté) n'est **pas** forcé :
la règle du point pur préserve la satisfiabilité, elle ne fige rien. Contre-exemple : le triangle
`{x=1, y=1}` a la solution `(x=0, y=1)` où `x` ne prend pas sa polarité pure. *(Erreur commise au
cycle 30, conservée ici.)*

---

## 2.4 — Le calme et l'impossible

**Définition.** Une couche est **calmable** s'il existe une affectation qui la calme ; sinon elle
est **impossible**.

**Dans la langue.** Deux mots, et pas de troisième. Une couche est possible ou elle ne l'est pas.
Ce qui est **gradué**, c'est le **coût** pour la calmer — pas la possibilité.

**Exemple.** `{x₁=1}` et `{x₁=0}` : impossible (aucune polarité de `x₁` ne calme les deux).

**Statut.** `[DÉFINITION]`

---

## CHAPITRE 3 — LES MESURES

## 3.1 — L'espace des solutions

**Définition.** L'**espace des solutions** d'une couche est l'ensemble des affectations qui la
calment. On le note `S`.

**Dans la langue.** C'est le paysage. Tout le reste du livre est une description de sa **forme**.

**Exemple.** Couche `{x₁=1, x₂=1}` sur `n=2` : `S = {10, 01, 11}`, trois points.

**Statut.** `[DÉFINITION]`

---

## 3.2 — La grappe

**Définition.** Deux solutions sont **voisines** si elles diffèrent par un seul transfert (distance
de Hamming `1`). Une **grappe** est une composante connexe de `S` pour cette relation. On note
`W` le nombre de grappes.

**Dans la langue.** Une grappe est une **vallée** : un ensemble de solutions qu'on peut visiter
sans jamais quitter les solutions.

**Exemple.** `S = {10, 01, 11}` : `10—11` voisines, `01—11` voisines → **une seule grappe**,
`W = 1`.

**Contre-exemple crucial.** `S = {00, 11}` (la fonction « les deux points égaux ») : `00` et `11`
ne sont **pas** voisines → **deux grappes isolées**, `W = 2`.

**Statut.** `[DÉFINITION]`

**Voir aussi.** 3.3, 5.1 (le pont), 6.4 (réfuté comme prédicteur).

---

## 3.3 — La plus grande grappe

**Définition.** La fraction de `S` contenue dans la plus grande grappe.

**Dans la langue.** Mesure de **concentration** : proche de `1`, l'espace est d'un seul tenant ;
proche de `1/|S|`, il est entièrement émietté.

**Exemple.** `S = {00, 11}` : deux grappes de `1` point → plus grande grappe `= 1/2 = 0,5`.

**Statut.** `[DÉFINITION]` — **`[RÉFUTÉ]` comme prédicteur** (cycle 32).

---

## 3.4 — Le diamètre

**Définition.** La distance de Hamming maximale entre deux solutions de `S`.

**Dans la langue.** L'**étendue** du paysage. Un diamètre `= n` signifie que deux solutions
diffèrent partout.

**Exemple.** `S = {10, 01}` : distance `2 = n` → diamètre maximal.

**Statut.** `[DÉFINITION]`

---

## 3.5 — Le gel (backbone)

**Définition.** Un point est **figé** si toutes les solutions lui donnent la même polarité. Le
**gel** est la fraction de points figés.

**Dans la langue.** Les **points figés** : ceux qu'on ne peut pas bouger sans tout casser. C'est
la mesure du **gel** de la couche — le même ordre que celui qui décrit un verre.

**Exemple.** `S = {110, 111}` : `x₁` et `x₂` valent `1` partout → figés ; `x₃` varie → libre.
Gel `= 2/3 ≈ 0,67`.

**Statut.** `[DÉFINITION]` — et **`[FRAGILE]` comme prédicteur** : voir 6.4.

**Note.** Le gel se lit **sans énumérer** : `16` solutions tirées au hasard suffisent pour
retrouver la corrélation du gel exact *(cycle 28, sur `n ≤ 14`)*. Mais cette lecture ne tient pas
en grand *(cycle 29)*.

---

## 3.6 — Le temps de relaxation

**Définition.** Le nombre de transferts nécessaires pour revenir dans `S` après avoir **perturbé**
une solution (on retourne `n/5` polarités au hasard). C'est le protocole des verres de spin.

**Dans la langue.** C'est **le thermomètre**. Il ne se lit que sur les couches **calmables** — sur
une couche impossible, il n'y a pas de relaxation, il y a absence. *(Erreur commise deux fois,
cycles 26 et 29, conservée.)*

**Exemple.** `S = {110, 111}`, on part de `110`, on perturbe `x₃` → `111`, qui est dans `S` :
temps `0`. On perturbe `x₁` → `010`, hors de `S` ; un transfert sur `x₁` ramène `110` : temps `1`.

**Statut.** `[DÉFINITION]` — et **`[CALCULÉ]`** comme phénomène (4.2).

---

## 3.7 — La connectivité `λ₂`

**Définition.** Le deuxième valeur propre du laplacien du graphe des points (deux points sont
reliés s'ils partagent un triangle), divisée par `n`.

**Dans la langue.** La **cohésion** de la couche : petit `λ₂` = goulot, grand `λ₂` = bien mélangée.

**Statut.** `[DÉFINITION]` — **`[RÉFUTÉ]` comme prédicteur** (cycle 32 : `6/15` puis `4/14`).

---

## 3.8 — L'écartement

**Définition.** L'écart-type des distances entre toutes les paires de solutions.

**Dans la langue.** La **dispersion** du paysage. C'est le paramètre `q` des verres.

**Statut.** `[DÉFINITION]` — **`[RÉFUTÉ]`** (cycle 31 : `9/15` puis `6/15`).

---

## CHAPITRE 4 — LES PHÉNOMÈNES

## 4.1 — Le bord d'impossibilité

**Définition.** Pour une taille `n` donnée, le **bord d'impossibilité** est l'épaisseur `δ_imp(n)`
où la proportion de couches calmables passe par la moitié.

**Dans la langue.** C'est le **rivage** : en dessous, la couche est presque toujours calmable ;
au-dessus, presque jamais.

**Exemple mesuré.** Pour `n = 8..20`, le bord se situe entre `4,4` et `5,3` *(cycles 34-35)*.

**Statut.** `[CALCULÉ]` — mais avec une **erreur de `±0,25`**, pas `±0,05` : voir 6.4.

---

## 4.2 — Le bord de viscosité

**Définition.** L'épaisseur `δ_visc(n)` où le **temps de relaxation** (3.6) est maximal.

**Dans la langue.** Le bord où la couche devient **visqueuse** : encore calmable, mais la
recherche s'y enlise. C'est le bord du **fluide**, pas celui du possible.

**Exemple mesuré.** `δ_imp ≈ 4,45` et `δ_visc ≈ 5,5` *(cycle 26, `n = 10..22`, deux protocoles)*.

**Statut.** `[CALCULÉ]` — **mesuré deux fois, avec deux thermomètres différents.**

**Voir aussi.** 4.5 (les deux bords).

---

## 4.3 — La criticité

**Définition.** Le fait que le temps de relaxation **culmine** près d'un bord, comme le temps de
relaxation d'un système physique diverge près d'une transition de phase (*critical slowing down*).

**Dans la langue.** Près du bord, le système ralentit. C'est vrai de l'eau qui gèle, de la
percolation, du blocage des grains — et de la couche.

**Exemple.** Le temps de relaxation mesuré croît d'un facteur `3` à `4` entre `δ = 2` et `δ ≈ 5,5`
*(cycle 25-26)*.

**Statut.** `[CALCULÉ]` pour l'existence du pic. **`[NON MESURÉ]`** pour l'exposant (4.4).

---

## 4.4 — Le recul du bord

**Définition.** Le fait que `δ_imp(n)` **décroît** quand `n` grandit.

**Ce qui est mesuré.** Une décroissance globale, mais **dont la valeur n'est pas établie**.

**Statut.** `[RÉTRACTÉ]`.

**L'histoire, et elle compte.** Le cycle 34 a annoncé un recul de `0,54` avec une erreur de
`±0,05`. Le cycle 35 a remesuré le **même** bord : `4,478` contre `4,729` — **écart `0,25`**.
L'erreur réelle est donc de `±0,25`, et le recul de `0,54` **n'est pas établi**.

**Ce qu'il faudrait.** `n ≥ 40`, `≥ 10` valeurs de `n`, `≥ 400` couches par point.

**La leçon.** *Une mesure de bord doit publier son erreur type calculée (`0,5/√k` propagée), jamais
une tolérance choisie à la main.*

---

## 4.5 — Les deux bords

**Définition.** Le constat que la couche possède **deux** bords distincts : celui où elle devient
**impossible** (4.1) et celui où elle devient **visqueuse** (4.2).

**Dans la langue.** Le **centre** n'est pas un point : c'est une **bande à deux bords**. Et la
difficulté vit au second — au bord du fluide, pas au bord du possible.

**Exemple mesuré.** `δ_imp ≈ 4,45`, `δ_visc ≈ 5,5` : écart d'environ `1,0`.

**L'analogie, et ce n'est pas une image.** Un **verre de spin** ne se fige pas quand il devient
impossible : il se fige **avant**, dans un état où les contraintes sont encore satisfaisables mais
où le système ne trouve plus son chemin. Deux températures : la dynamique et la thermodynamique.

**Statut.** `[CALCULÉ]` — deux protocoles, deux graines.

---

## CHAPITRE 5 — LES PONTS

## 5.1 — Le pont composantes ↔ feuilles

**Définition.** Un **arbre de décision linéaire** est un arbre dont chaque nœud teste le signe
d'une forme affine. Ses **feuilles** sont les régions terminales.

> **Pont.** Si une couche est décidée par un arbre de décision linéaire à `k` feuilles, alors le
> nombre de grappes de son espace de solutions vérifie `W ≤ k`.

**Dans la langue.** *Beaucoup de vallées ⇒ beaucoup de feuilles.* Le nombre de morceaux de
l'espace des solutions minore le nombre de questions qu'il faut poser pour décider.

**Exemple — et il est serré.** La fonction **XOR** sur `n = 2` : `S = {10, 01}`, deux points non
voisins, donc `W = 2`. Un arbre de décision linéaire pour XOR demande `3` feuilles. On a bien
`W = 2 ≤ 3`.

**Exemple — et il est maximal.** La fonction « exactement `n/2` points à `1` » sur `n = 4` :
`S = {1100, 1010, 1001, 0110, 0101, 0011}`, six points, aucun voisin → `W = 6 = C(4,2)`. Le pont
exige `k ≥ 6`.

**Statut.** `[CONJECTURE]` — **`2 400` arbres aléatoires, `11 992` demi-espaces, `5 694` cas
exhaustifs en `n ≤ 4` : zéro contre-exemple.** La preuve a **un trou identifié** : le
**franchissement** (une grappe peut traverser l'hyperplan de la racine, et le décompte « à gauche »
+ « à droite » ne se recolle pas seul).

**Le lemme qui manquait.** *Les points du cube dans un demi-espace sont toujours connexes.*
Vérifié `17 686` fois, exhaustif en `n ≤ 4`. C'est ce qui répare l'argument « feuille convexe donc
connexe », qui était un **saut** (connexité dans `Rⁿ` ≠ connexité dans le cube).

---

## 5.2 — La borne d'arrangement

**Définition.** `k` hyperplans en dimension `n` découpent l'espace en au plus
`Σ_{i≤n} C(k,i)` régions. Pour `k ≤ n` cela vaut `2^k` ; pour `k > n`, environ `kⁿ/n!`.

**Dans la langue.** C'est la **capacité** d'un arbre : combien de régions il peut distinguer avec
`k` questions. La borne est **logarithmique** tant que `k ≤ n`, puis **polynomiale** — c'est-à-dire
que le pont **s'affaiblit** dès que l'arbre est plus profond que la dimension.

**Statut.** `[CALCULÉ]` — vérifié en arithmétique entière (cycle 16), et le facteur
`n/(n!)^{1/n}` tend vers `e` (cycle 18).

---

## 5.3 — Le registre de compression

**Définition.** Pour une structure donnée, `ρ = d / log₂N` où `d` est la longueur de sa description
en bits et `N` la taille de son espace.

| `ρ → 0` | `ρ = Θ(1)` | `ρ → ∞` |
|---|---|---|
| **succinct** | **constant** | **explicite** |

**Dans la langue.** Une **description courte d'un espace énorme** porte un nom différent partout :
un circuit en informatique, un **hamiltonien local** en physique, les règles d'un jeu en économie,
un génome en biologie, une formule en mathématiques.

**Exemple mesuré** (cycle 24) :

| structure | `ρ` | régime |
|---|---|---|
| grille `4ⁿ` | 0,167 | succinct |
| graphe des transferts | 0,537 | constant |
| hamiltonien local | 8,000 | constant |
| **3-SAT** | **72** | **explicite** |

**La conséquence, et elle est contre-intuitive.** `3-SAT` **n'est pas** dans le régime comprimé :
sa description est plus longue que `log₂` de son espace. **La loi de compression n'explique donc
pas `SAT`.** Réduire `3-SAT` à un hamiltonien local, c'est tenter de le faire **passer** dans le
régime comprimé — c'est structurellement la bonne direction, et c'est ce que la démarche t-J
visait.

**Statut.** `[CALCULÉ]` — `210/210` contrôles.

---

## 5.4 — La parité

**Définition.** Dans tout espace fini, le nombre d'objets de **degré impair** est pair.

**Dans la langue.** Le même argument dans cinq disciplines :

| discipline | l'objet impair |
|---|---|
| combinatoire | sommet de degré impair (poignées de main) |
| théorie des jeux | équilibre de Nash (nombre impair, générique) |
| physique statistique | configuration de bord |
| topologie | point du bord d'une variété |
| algorithmique | « deuxième extrémité » (`PPA`/`PPAD`) |

**Exemple mesuré** (cycle 23). Le **coût de la recherche** est la **taille de l'espace** :

| `n` | explicite | coût / bit | succinct | coût / bit |
|---|---|---|---|---|
| 10 | 9 | 0,12 | 1 023 | 13,8 |
| 20 | 19 | 0,23 | 1 048 575 | **12 483** |

**La leçon.** *Ce n'est pas la dimension qui est exponentielle : c'est l'espace qui est
exponentiellement plus grand que sa description.*

**Statut.** `[CALCULÉ]` — `130/130` contrôles.

---

## CHAPITRE 6 — CE QUI EST VRAI, CE QUI EST FAUX

## 6.1 — Les trois démonstrations

| énoncé | ce qu'il dit |
|---|---|
| **Pont** `W ≤ k` | le nombre de vallées minore le nombre de feuilles *(conjecture, trou identifié)* |
| **Comptage** | un invariant court ne peut pas reconnaître une instance longue |
| **Contractilité** | un complexe quasi plein a `β = (1,0,0)` : l'invariant s'effondre |

## 6.2 — Les calculs qui tiennent

| énoncé | ce qu'il dit |
|---|---|
| trois régimes du pont | la borne est **linéaire** en dimension 1, pas logarithmique |
| grille serrée | le facteur tend vers `e`, prouvé en arithmétique entière |
| **les deux bords** | la difficulté culmine au bord de **viscosité** |
| registre de compression | `SAT` est **explicite**, pas comprimé |
| catalogue | `55` formes pour `57` espaces |

## 6.3 — Les réfutations

**Neuf pistes fermées.** Un invariant qui prédit la difficulté **n'existe pas** dans les familles
testées :

| famille | survivants |
|---|---|
| invariants locaux (occurrences, bords, points purs, gel, max) | **0 / 6** |
| invariants non locaux (grappes, plus grande, étalement, vide, `λ₂`) | **0** en grand |
| classification (seuils, hors échantillon, test de permutation) | **0** (`p ≥ 0,18`) |
| en grand (`n = 16..20`) | **0** |

> **La difficulté d'une couche ne se lit pas depuis la couche. Elle ne se lit que depuis la
> recherche.**

## 6.4 — Les rétractations

| résultat annoncé | ce qui est arrivé |
|---|---|
| le gel prédit la difficulté (cycle 27) | **`[FRAGILE]`** : ne survit pas au second thermomètre |
| le recul de `0,54` (cycle 34) | **`[RÉTRACTÉ]`** : erreur réelle `±0,25`, pas `±0,05` |

**C'est la partie la plus importante du livre.** Un programme qui ne se rétracte jamais ne vaut
rien.

## 6.5 — Les conjectures

| énoncé | soutien | trou |
|---|---|---|
| `W ≤ k` (pont fort) | 17 686 vérifications | le franchissement |
| demi-espace ⇒ connexe | 17 686 vérifications, exhaustif `n ≤ 4` | preuve générale |
| le bord suit une loi de puissance | non établi | instrument trop petit |

---

## CHAPITRE 7 — ÉTUDES DE CAS

*Sept cas, tous calculables à la main. Chacun illustre une notion et une seule.*

## Étude 1 — La couche la plus simple : `(x₁ ∨ x₂)`

**L'objet.** `n = 2`, un triangle : `{x₁=1, x₂=1}`. Épaisseur `δ = 1/2`.

**Calcul à la main.** Les quatre affectations :

| affectation | `x₁=1` ? | `x₂=1` ? | calme ? |
|---|---|---|---|
| `00` | non | non | **non** |
| `01` | non | oui | oui |
| `10` | oui | non | oui |
| `11` | oui | oui | oui |

`S = {01, 10, 11}` — trois solutions.

**Les mesures.** `10—11` voisines, `01—11` voisines → **une seule grappe**, `W = 1`. Plus grande
grappe `= 1,0`. Gel `= 0` (chaque point prend les deux polarités). Diamètre `= 2`.

**La leçon.** Une couche très mince (`δ = 0,5`) est **molle** : l'espace des solutions est d'un
seul tenant. C'est le régime d'en dessous du rivage.

---

## Étude 2 — Le pont serré : XOR

**L'objet.** La fonction « `x₁` et `x₂` différents ».

**Calcul à la main.** `S = {10, 01}`. Deux points, distance `2` → **non voisins** → `W = 2`.

**L'arbre de décision.** Testons `x₁ ≤ 0,5` :
- à gauche `{00, 01}` : `00` donne `0`, `01` donne `1` → **il faut re-tester** ;
- à droite `{10, 11}` : `10` donne `1`, `11` donne `0` → **il faut re-tester**.

Donc au moins `3` feuilles. Et `W = 2 ≤ 3` ✓.

**La leçon.** Le pont est **serré à une unité près** sur le plus petit exemple non trivial. Et
`W = 2` est bien le nombre de « morceaux » de la réponse : c'est ce que le pont compte.

---

## Étude 3 — Le pont maximal : « exactement 2 points sur 4 »

**L'objet.** `n = 4`, la fonction qui accepte `x` s'il a exactement deux `1`.

**Calcul à la main.** `S = {1100, 1010, 1001, 0110, 0101, 0011}` — `C(4,2) = 6` points.

Deux points quelconques diffèrent par **au moins** `2` coordonnées (ils ont le même poids) → **aucun
voisin** → **six grappes isolées**, `W = 6`.

**Le pont.** `k ≥ W = 6`. Un arbre de décision linéaire pour cette fonction demande au moins `6`
feuilles.

**La généralisation.** « exactement `n/2` points à `1` » donne `W = C(n, n/2) ≈ 2ⁿ/√n`. **Le pont
donne donc une borne exponentielle** — pour les arbres de décision linéaires.

**La leçon, et c'est la plus importante du livre.** Le pont **marche**. Il donne de
l'exponentiel. Mais dans un modèle — l'arbre de décision linéaire — où l'exponentiel était déjà
connu. **Pour les circuits, il ne dit rien.** Ce n'est pas la borne qui est faible : c'est le
modèle qui est petit.

---

## Étude 4 — La parité : le chemin

**L'objet.** Un chemin `1—2—…—n` : `n` sommets, `n−1` arêtes. Deux sommets de degré impair : `1`
et `n`.

**Le principe.** Dans tout graphe fini, le nombre de sommets de degré impair est **pair**. Donc si
tu en tiens un, il en existe un autre.

**Calcul à la main.** Partons de `1`, suivons les arêtes sans revenir : `1→2→…→n`. Longueur :
`n−1`. On arrive sur `n`, de degré impair ✓.

**Le coût.** `n−1` transferts pour une description de `n` bits : **linéaire**.

**La comparaison, et c'est le cœur du chapitre 5.4.** Si le même graphe est décrit par un **petit
programme** de `n` bits mais possède `2ⁿ` sommets, la course coûte `2ⁿ−1` : **exponentiel**. Même
principe, même algorithme, **coût changé par la seule compression de la description**.

**La leçon.** *Le coût d'un argument de parité est la taille de son espace, et cette taille peut
être exponentiellement plus grande que sa description.*

---

## Étude 5 — L'arrangement : `k` droites, combien de régions ?

**L'objet.** Dans le plan (`n = 2`), `k` droites en position générale.

**Calcul à la main.** `k = 1` → `2` régions. `k = 2` → `4`. `k = 3` → `7`. Formule :
`1 + k + C(k,2)`.

**La vérification par la formule d'arrangement.** `Σ_{i≤n} C(k,i) = C(k,0) + C(k,1) + C(k,2)` :
`k=1` → `1+1+0 = 2` ✓ ; `k=2` → `1+2+1 = 4` ✓ ; `k=3` → `1+3+3 = 7` ✓.

**La leçon.** Un arbre de `k` questions en dimension `n` ne peut distinguer que
`Σ_{i≤n} C(k,i)` régions. Tant que `k ≤ n`, cela vaut `2^k` : chaque question double la capacité.
**Au-delà, la capacité croît comme `kⁿ/n!`, donc beaucoup plus lentement que `2^k`.** Pour
`k = 10`, `n = 2` : `56` régions, contre `1 024` si chaque question doublait encore.

> **L'arbre perd en efficacité dès qu'il est plus profond que la dimension.** C'est pourquoi le
> pont est logarithmique en petite dimension et s'effondre ensuite.

---

## Étude 6 — La couche impossible, et le piège du thermomètre

**L'objet.** `n = 1`, deux triangles : `{x=1}` et `{x=0}`.

**Calcul à la main.** Aucune polarité de `x` ne calme les deux → **impossible**. `S = ∅`.

**Le piège, et il a été commis deux fois.** Si l'on mesure le « temps de relaxation » sur cette
couche en lançant une course, elle ne trouve jamais de solution et **atteint le plafond**. Le
« temps » mesuré est alors **le plafond**, pas une relaxation.

> **Un temps de relaxation n'existe que si le système peut relaxer.**

**La leçon.** Sur une couche impossible, il n'y a pas de relaxation : il y a **absence**. Mélanger
les deux fait mesurer son propre instrument.

---

## Étude 7 — Une couche réelle au bord

**L'objet.** `n = 20`, `δ = 4,4`, soit `m = 88` triangles tirés au hasard.

**Ce qu'on observe** *(cycles 25-26, 30-35)* :
- environ **une couche sur deux** est calmable ;
- celles qui le sont mettent **beaucoup plus de transferts** que celles de `δ = 2` (facteur `3` à
  `4`) ;
- certaines couches **calmables** ne sont **jamais** calmées par la recherche : c'est le **noyau
  dur**, dont la taille croît avec `n` (`0,12` à `n=10`, `0,45` à `n=20`).

**La leçon.** C'est le régime du **bord**. La difficulté n'est pas dans la couche : elle est dans
la **position** de la couche par rapport au bord.

---

## CHAPITRE 8 — LA MÉTHODE

*Ce chapitre n'est pas décoratif : c'est lui qui a détruit deux résultats du programme.*

## 8.1 — Les deux thermomètres

**Règle.** Tout résultat corrélationnel doit être reproduit avec **deux mesures différentes** du
temps de relaxation :

1. **départ au hasard** — on part d'une polarisation tirée ;
2. **perturbation → retour** — on part d'une solution, on retourne `n/5` polarités, on mesure le
   retour.

**Pourquoi.** Un résultat qui change de signe quand on change de thermomètre n'est pas une
prédiction. C'est arrivé : le gel donnait `+0,12` à `+0,38` avec le premier thermomètre, et
`−0,95` avec le second.

## 8.2 — Le test hors échantillon

**Règle.** Tout critère choisi **après** avoir vu les données exige une **graine neuve**.

**Pourquoi.** Au cycle 31, j'ai changé le critère (du « positif » au « de signe ») après avoir vu
les résultats. Le test hors échantillon a éliminé **deux des trois** candidats.

## 8.3 — L'erreur type calculée

**Règle.** Une mesure de bord publie son erreur type : `σ = 0,5/√k` pour `k` couches par point,
propagée par la bissection.

**Pourquoi.** Le cycle 34 a annoncé `±0,05` ; la réalité était `±0,25`. **Cinq fois trop court.**

## 8.4 — Le témoin constant

**Règle.** Toute batterie de classifieurs contient un invariant **constant**, dont l'exactitude
équilibrée doit valoir **exactement `0,5`**.

**Pourquoi.** Si le témoin ne vaut pas `0,5`, la métrique est mal calculée. C'est un contrôle du
**mètre**, pas de la mesure.

## 8.5 — Les cinq fautes récurrentes, et leurs noms

| faute | ce qu'elle fait | où elle a été commise |
|---|---|---|
| **la tautologie** | un contrôle qui simule la vérification (`or True`) | cycle 16 |
| **le comptage des points libres** | `#SAT` oublie les points hors triangles | cycle 27 |
| **la monotonie pas à pas** | exiger le monotone là où il n'y a qu'une tendance | cycles 24 **et** 34 |
| **le tirage neuf** | revérifier un encadrement avec d'autres échantillons | cycle 34 |
| **la tolérance numérique** | confondre erreur d'arrondi et erreur de maths | cycle 32 |

> **Ces cinq fautes sont dans le livre pour être évitées, pas pour être excusées.**

---

## CHAPITRE 9 — INDEX

**A** — affectation 1.2 · arrangement 5.2 · arbre de décision linéaire 5.1

**B** — backbone 3.5 · bord d'impossibilité 4.1 · bord de viscosité 4.2

**C** — calme 2.4 · course 2.2 · couche 1.4 · criticité 4.3

**D** — demi-rotation 2.3 · diamètre 3.4

**E** — épaisseur 1.5 · espace des solutions 3.1 · écartement 3.8

**G** — gel 3.5 · grappe 3.2

**I** — impossible 2.4

**O** — occurrence 1.6

**P** — parité 5.4 · plus grande grappe 3.3 · point 1.1 · polarité 1.2 · pont 5.1

**R** — réduction 2.3 · registre de compression 5.3 · relaxation (temps) 3.6 · rivage 4.1

**T** — transfert 2.1 · triangle 1.3

**V** — viscosité 4.2

---

## Les sept phrases du livre

1. Un **point** a une **polarité**. Trois points font un **triangle**. Une famille de triangles
   fait une **couche**.
2. L'**épaisseur** `δ = m/n` est le seul paramètre.
3. Un **transfert** retourne une polarité. Une suite de transferts est une **course**.
4. L'**espace des solutions** a une **forme** : des **grappes**, un **gel**, un **diamètre**.
5. La couche a **deux bords** : celui du possible, et celui du **fluide**. La difficulté vit au
   second.
6. Le **pont** dit : beaucoup de vallées ⇒ beaucoup de feuilles. Il est vrai, il donne de
   l'exponentiel — dans le mauvais modèle.
7. **Aucun invariant ne prédit la difficulté depuis la couche.** Neuf familles testées, zéro
   survivant.

> *Un livre qui ne se rétracte jamais ne vaut rien. Celui-ci s'est rétracté deux fois, et il
> continue.*

---

# LIVRE II — LES OBJETS ÉTENDUS

*Vingt objets. Le Livre I en définissait six ; voici les quatorze autres, et les six repris avec
leur forme complète.*

---

## II.1 — Le cube

**Définition.** Le **cube** `{0,1}ⁿ` est l'ensemble des `2ⁿ` affectations de `n` points.

**Dans la langue.** C'est le **monde** où vivent toutes les solutions. Sa taille est
`2ⁿ` — c'est-à-dire l'exponentiel qui rend tout difficile.

**Exemple.** `n = 3` : `000, 001, 010, 011, 100, 101, 110, 111` — huit points.

**Statut.** `[DÉFINITION]`

**Voir aussi.** II.2 (distance), II.3 (graphe), III.13 (`#SAT`).

---

## II.2 — La distance de Hamming

**Définition.** La **distance** entre deux affectations est le nombre de points où elles diffèrent.

**Dans la langue.** Le nombre de **transferts** qu'il faut pour aller de l'une à l'autre. C'est la
métrique naturelle de la langue : elle compte les gestes, pas les coordonnées.

**Exemple.** `d(1010, 0110) = 2` : les points `1` et `2` diffèrent.

**Statut.** `[DÉFINITION]`

**Voir aussi.** 2.1 (transfert), 3.4 (diamètre).

---

## II.3 — Le graphe du cube

**Définition.** Le graphe dont les sommets sont les `2ⁿ` affectations et dont les arêtes relient
les affectations à distance `1`.

**Dans la langue.** C'est le **réseau des gestes** : deux sommets voisins sont à **un transfert**
l'un de l'autre. Toutes les notions de connexité du livre sont relatives à ce graphe.

**Exemple.** `n = 2` : un carré — `00—01`, `00—10`, `01—11`, `10—11`.

**Statut.** `[DÉFINITION]`

**Attention.** La connexité dans `Rⁿ` et la connexité dans ce graphe sont **différentes**. C'est
exactement le saut qui a rendu le pont du cycle 13 douteux, et que le lemme II.20 répare.

**Voir aussi.** 3.2 (grappe), 5.1 (pont), II.20 (demi-espace).

---

## II.4 — Le littéral

**Définition.** Un **littéral** est un point **muni** d'une polarité exigée : `xᵢ = 1` ou
`xᵢ = 0`.

**Dans la langue.** Un littéral est un **sommet orienté** du triangle : ce n'est pas le point, c'est
le point avec son exigence.

**Exemple.** Dans `{x₁=1, x₂=0, x₃=1}`, il y a trois littéraux : `x₁=1`, `x₂=0`, `x₃=1`.

**Statut.** `[DÉFINITION]`

**Voir aussi.** 1.3 (triangle), IX (glossaire : *clause*).

---

## II.5 — Le graphe des points

**Définition.** Le **graphe des points** relie deux points s'ils apparaissent dans un même
triangle.

**Dans la langue.** C'est le **squelette** de la couche : qui parle à qui. Sa cohésion est `λ₂`
(3.7).

**Exemple.** Couche `{x₁=1,x₂=1,x₃=0}` : arêtes `x₁—x₂`, `x₁—x₃`, `x₂—x₃` — un triangle.

**Statut.** `[DÉFINITION]` — et `[RÉFUTÉ]` comme prédicteur via `λ₂` (6.3).

**Voir aussi.** 3.7 (`λ₂`), II.6 (graphe des solutions).

---

## II.6 — Le graphe des solutions

**Définition.** Le graphe dont les sommets sont les solutions et les arêtes les paires de solutions
à distance `1`.

**Dans la langue.** C'est le **paysage** lui-même : ses composantes sont les **grappes** (3.2).

**Exemple.** `S = {01, 10, 11}` : arêtes `01—11` et `10—11` → une seule composante.

**Statut.** `[DÉFINITION]`

**Voir aussi.** 3.2 (grappe), III.12 (grappes en nombre).

---

## II.7 — Le graphe des transferts

**Définition.** Pour un entier `N`, le **graphe des transferts** a pour sommets les triplets
`(a, b, c)` d'entiers positifs de somme `N`, et pour arêtes les transferts d'une unité d'une
composante à une autre.

**Dans la langue.** C'est un **modèle jouet** de la langue : les points y sont des triplets, les
gestes des transferts. Il sert à mesurer ce qu'un graphe **explicite** coûte.

**Exemple.** `N = 3` : `(3,0,0), (2,1,0), (1,1,1)` et leurs permutations — `10` sommets en tout,
et `C(N+2,2) = 10` ✓.

**Statut.** `[DÉFINITION]` — et `[CALCULÉ]` : sa taille est `C(N+2,2)`, sa description `⌈log₂N⌉`
bits, donc `ρ = 0,537` (III.16).

**Voir aussi.** III.16 (compression), 5.4 (parité).

---

## II.8 — Le complexe de drapeau

**Définition.** Pour un graphe, le **complexe de drapeau** a pour simplexes les cliques du graphe :
un ensemble de `k` points mutuellement reliés est un simplexe de dimension `k−1`.

**Dans la langue.** C'est la **forme topologique** de la couche : les triangles de points
mutuellement liés s'assemblent en volumes, et l'on regarde les **trous**.

**Exemple.** Un graphe complet à `m` sommets donne un simplexe plein de dimension `m−1` — donc
**contractile**, donc `β = (1,0,0)`.

**Statut.** `[DÉFINITION]` — et `[CALCULÉ]` : au bord, ces complexes sont **quasi pleins**
(simplexes de dimension `6` à `8` pour `n = 20`), donc contractiles. C'est ce qui a tué le décodeur
topologique (6.3).

**Voir aussi.** III.9 (nombres de Betti), III.10 (Euler).

---

## II.9 — Le complexe de Vietoris-Rips

**Définition.** Pour un ensemble de points muni d'une distance et un seuil `ε`, le complexe de
**Vietoris-Rips** contient un simplexe dès que toutes ses paires sont à distance `≤ ε`.

**Dans la langue.** C'est la version **métrique** du complexe de drapeau : on relie ce qui est
proche, et l'on regarde ce que cela forme.

**Exemple.** `ε = 1`, quatre points à distance mutuelle `≤ 1` → un tétraèdre plein.

**Statut.** `[DÉFINITION]` — et `[CALCULÉ]` : c'est l'objet de la « loi 1 » des travaux V9, réfutée
au cycle 22 (`4` signatures, `3` collisions mixtes).

**Voir aussi.** II.8, III.9.

---

## II.10 — La grille

**Définition.** La **grille** `{0, …, t−1}ⁿ` est l'ensemble des points à coordonnées entières
bornées.

**Dans la langue.** C'est le **treillis** sur lequel le pont atteint sa borne : le cycle 17 a montré
que la grille **réalise** l'égalité `W = Σ C(k,i)`.

**Exemple.** `t = 2`, `n = 2` : quatre points, un carré.

**Statut.** `[DÉFINITION]` — et `[CALCULÉ]` : la grille est le **témoin de serrage** du pont.

**Voir aussi.** 5.2 (arrangement), IV.3 (borne).

---

## II.11 — L'arrangement d'hyperplans

**Définition.** Un ensemble de `k` hyperplans en dimension `n` découpe l'espace en régions
convexes. Leur nombre est au plus `Σ_{i≤n} C(k,i)`.

**Dans la langue.** C'est la **capacité maximale** d'un arbre de `k` questions linéaires.

**Exemple.** `k = 3`, `n = 2` : `1 + 3 + 3 = 7` régions.

**Statut.** `[CALCULÉ]` — vérifié en arithmétique entière (cycle 16).

**Voir aussi.** 5.2, IV.3.

---

## II.12 — L'arbre de décision linéaire

**Définition.** Un arbre binaire dont chaque nœud interne teste le signe d'une forme affine
`w·x − t`, et dont chaque feuille porte une réponse.

**Dans la langue.** C'est le **modèle** du pont : `k` questions, `k+1` feuilles, et le pont relie
les feuilles aux **grappes**.

**Exemple.** XOR sur `n = 2` : trois feuilles suffisent, et `W = 2`.

**Statut.** `[DÉFINITION]` — et c'est **le** modèle où le pont donne de l'exponentiel (IV.1).

**Attention.** Ce modèle est **petit** : ce n'est pas un circuit. C'est là que le pont casse pour
`P vs NP` (IV.1, § portée).

**Voir aussi.** 5.1, II.13, IV.1.

---

## II.13 — Le circuit booléen

**Définition.** Un assemblage de portes `ET`, `OU`, `NON` en un graphe acyclique, avec `n` entrées
et une sortie.

**Dans la langue.** C'est le **vrai** modèle de `P vs NP` — et celui que le pont **ne touche pas**.

**Exemple.** Un circuit de taille `s` peut être transformé en arbre de décision de taille
`2^s` — **exponentiellement plus grand**. C'est la perte qui vide le pont de sa force.

**Statut.** `[DÉFINITION]`

**Voir aussi.** IV.1 (portée), VIII.6 (`P vs NP`).

---

## II.14 — La description succincte

**Définition.** Une **description** est **succincte** quand sa longueur `d` est polynomiale en `n`
alors que l'espace décrit a `2^Θ(n)` objets.

**Dans la langue.** Un **petit programme pour un monde énorme**. C'est le régime où la parité
devient chère (5.4).

**Exemple.** `succ(i) = i+1` sur `2ⁿ` sommets : description `n` bits, espace `2ⁿ`.

**Statut.** `[DÉFINITION]` — et `[CALCULÉ]` : `ρ = 1` pour le régime succinct, `ρ ≫ 1` pour
l'explicite (III.16).

**Voir aussi.** III.16, 5.4.

---

## II.15 — La table de vérité

**Définition.** La liste des `2ⁿ` valeurs d'une fonction sur le cube.

**Dans la langue.** C'est l'objet **explicite** par excellence : tout est écrit, rien n'est
comprimé.

**Exemple.** `n = 20` : un million de lignes.

**Statut.** `[DÉFINITION]` — et `[CALCULÉ]` : `ρ = 2ⁿ/n`, donc **explicite** (III.16).

**Voir aussi.** II.14 (le contraire), 5.3 (registre).

---

## II.16 — Le hamiltonien local

**Définition.** Une somme de termes, chacun ne portant que sur un nombre **borné** de points, et
dont l'énergie totale est à minimiser.

**Dans la langue.** C'est la **physique** du régime succinct : `n` paramètres décrivent `2ⁿ` états.
Le modèle t-J en est un.

**Exemple.** `n` couplages à deux corps : `n` nombres réels, `2ⁿ` configurations.

**Statut.** `[DÉFINITION]` — et `[CALCULÉ]` : `ρ = 8` **constant**, donc régime **comprimé**
(III.16). C'est pourquoi réduire `3-SAT` à un hamiltonien local serait structurellement la bonne
direction.

**Voir aussi.** III.16, 5.3, VIII.7.

---

## II.17 — Le point figé

**Définition.** Un point est **figé** si toutes les solutions lui donnent la même polarité ; sinon
il est **libre**.

**Dans la langue.** Les **points figés** sont ceux qu'on ne peut pas bouger sans tout casser. Leur
fraction est le **gel** (3.5).

**Exemple.** `S = {110, 111}` : `x₁, x₂` figés, `x₃` libre.

**Statut.** `[DÉFINITION]` — et `[FRAGILE]` comme prédicteur (6.4).

**Voir aussi.** 3.5, 2.3 (la réduction calcule du gel gratuitement).

---

## II.18 — Le point de bord

**Définition.** Un point dont l'occurrence (1.6) vaut `1`.

**Dans la langue.** Un point qui ne tient qu'à **un** triangle : fragile, et souvent figé par la
réduction.

**Exemple.** Couche `{x₁=1,x₂=0,x₃=1}`, `{x₁=0,x₂=1,x₃=1}` : aucun point de bord (occurrence 2
partout).

**Statut.** `[DÉFINITION]` — et `[RÉFUTÉ]` comme prédicteur (6.3).

**Voir aussi.** 1.6, 6.3.

---

## II.19 — Le point pur

**Définition.** Un point dont la polarité n'apparaît que d'**un seul côté** dans toute la couche.

**Dans la langue.** Un point **penché** : on peut le fixer sans perdre de solution.

**Exemple.** Triangle `{x=1, y=1}` : `x` et `y` sont purs.

**Statut.** `[DÉFINITION]`

**Attention, et c'est une erreur conservée.** Un point pur n'est **pas** figé : la règle du point
pur **préserve la satisfiabilité**, elle ne fige rien. Contre-exemple : `(x=0, y=1)` est solution
de `{x=1,y=1}`, et `x` n'y prend pas sa polarité pure. *(Faute commise au cycle 30, corrigée.)*

**Voir aussi.** 2.3 (réduction), V.14 (les fautes).

---

## II.20 — Le demi-espace (et le lemme)

**Définition.** Un **demi-espace** est l'ensemble `{x ∈ Rⁿ : w·x ≤ t}`.

**Le lemme, et c'est le fait central du Livre IV.**

> **Lemme.** Les points du cube contenus dans un demi-espace sont **toujours connexes** dans le
> graphe du cube.

**Dans la langue.** Une **question** (un test linéaire) ne peut pas **couper** le cube en morceaux
disjoints : ce qu'elle garde est d'un seul tenant.

**Exemple.** `w = (1,−1)`, `t = 0` sur `n = 2` : garde `00, 01, 11` — connexe ✓.

**Statut.** `[CONJECTURE]` — **`17 686` vérifications, zéro déconnexion**, et **exhaustif** pour
`n = 3, 4` (poids `[−2,2]`). C'est ce lemme qui répare le pont du cycle 13.

**Voir aussi.** 5.1, IV.2.

---

# LIVRE III — LES MESURES ÉTENDUES

*Le Livre I définissait huit mesures. En voici douze autres, avec leurs valeurs mesurées.*

---

## III.9 — Les nombres de Betti

**Définition.** Pour un complexe, `β₀` est le nombre de composantes connexes, `β₁` le nombre de
trous, `β₂` le nombre de cavités.

**Dans la langue.** La **forme topologique** : combien de morceaux, combien de trous, combien de
bulles.

**Exemple.** Un cercle : `β = (1,1,0)`. Une sphère : `β = (1,0,1)`. Un simplexe plein :
`β = (1,0,0)`.

**Statut.** `[DÉFINITION]` — et `[CALCULÉ]` : sur les couches au bord, les complexes sont **quasi
pleins**, donc `β = (1,0,0)` **toujours**. L'invariant est **aveugle** exactement là où il faudrait
qu'il voie (cycle 22).

**Voir aussi.** III.10, 6.3 (le décodeur tué).

---

## III.10 — La caractéristique d'Euler

**Définition.** `χ = Σ_k (−1)^k · (nombre de simplexes de dimension k)`.

**Dans la langue.** Un **comptage signé** de la forme. Pour un complexe de dimension `d`,
`χ = β₀ − β₁ + β₂ − … ± β_d`.

**Exemple.** Un carré plein : `4` sommets, `4` arêtes, `1` face → `χ = 4 − 4 + 1 = 1` ✓.

**Statut.** `[DÉFINITION]`

**Attention, et c'est une faute conservée.** J'ai d'abord écrit `χ = V − E + T`, formule valable
en dimension `2` seulement. Or les complexes de drapeau des couches montent en **dimension `6` à
`8`** : la formule était fausse, et le contrôle avec elle. *(Faute du cycle 22, corrigée.)*

**Voir aussi.** III.9, V.14.

---

## III.11 — Le laplacien de Hodge

**Définition.** L'opérateur `Δ = ∂∂* + ∂*∂` sur les chaînes d'un complexe. Son **gap spectral**
`λ₂` mesure la « rigidité » de la forme.

**Dans la langue.** La **tension** de la forme : petite, la forme est molle ; grande, elle est
rigide.

**Exemple.** Un cercle régulier : `λ₂ > 0` ; un cercle très allongé : `λ₂ → 0`.

**Statut.** `[DÉFINITION]` — et `[CALCULÉ]` : c'était la « loi 2 » des travaux V9 ; mesurée à `7`
valeurs sur `256` formules, avec `1` collision mixte. **Jamais réfutée, jamais confirmée.**

**Voir aussi.** III.9, 6.3.

---

## III.12 — L'entropie des barres

**Définition.** L'entropie de la distribution des longueurs de barres en homologie persistante.

**Dans la langue.** La **diversité des durées de vie** des trous : quand meurent-ils, et à quelle
vitesse.

**Exemple.** Un tore qui se remplit : les barres ont des longueurs échelonnées.

**Statut.** `[DÉFINITION]` — et `[RÉFUTÉ]` : mesurée à `13` valeurs sur `256` formules, avec `1`
collision mixte (cycle 21).

**Voir aussi.** III.9.

---

## III.13 — Le nombre de solutions (`#SAT`)

**Définition.** Le cardinal de `S`.

**Dans la langue.** La **taille** du paysage. Attention : c'est un nombre, pas une mesure de
forme.

**Exemple.** `(x₁∨x₂)` : `|S| = 3` sur `4` possibles.

**Statut.** `[DÉFINITION]`

**Attention, et c'est une faute conservée.** Le comptage doit multiplier par `2^(n − #points
apparaissants)` : les points **libres** comptent. Mon premier compteur les oubliait — il rendait
`3` là où il fallait `7`. *(Faute du cycle 27, corrigée.)*

**Voir aussi.** III.14, V.14.

---

## III.14 — L'entropie des solutions

**Définition.** `log₂|S| / n`.

**Dans la langue.** Combien de **bits de liberté** par point. Proche de `1`, la couche est molle ;
proche de `0`, elle est figée.

**Exemple.** `|S| = 2ⁿ` (aucune contrainte) → entropie `1`. `|S| = 1` → entropie `0`.

**Statut.** `[DÉFINITION]` — **`[RÉFUTÉ]`** comme prédicteur (cycle 30).

**Voir aussi.** III.13, 3.5.

---

## III.15 — Le noyau dur

**Définition.** La fraction des couches **calmables** que la recherche locale ne calme **pas** dans
son budget de transferts.

**Dans la langue.** La **difficulté résiduelle** : ce qui reste dur même quand on sait que c'est
possible.

**Exemple mesuré.** `0,12` à `n = 10`, `0,33` à `n = 12`, `0,45` à `n = 20` (cycle 26).

**Statut.** `[DÉFINITION]` — et `[CALCULÉ]` : il **croît avec la taille**, ce qui en fait le seul
objet du programme qui ne se dissout pas en grand. Mais il dépend de l'algorithme de recherche :
ce n'est pas un invariant de la couche.

**Voir aussi.** 3.6, 4.2.

---

## III.16 — Le ratio de compression `ρ`

**Définition.** `ρ = d / log₂N`, où `d` est la longueur de description en bits et `N` la taille de
l'espace décrit.

**Dans la langue.** Combien de **bits de description** par **bit d'espace**. `ρ = 1` : compression
maximale. `ρ ≫ 1` : tout est écrit.

**Exemple mesuré** (cycle 24, `n = 21`) :

| structure | `ρ` | régime |
|---|---|---|
| grille `4ⁿ` | 0,167 | succinct |
| graphe des transferts | 0,537 | constant |
| hamiltonien local | 8,000 | constant |
| chemin explicite | 23,905 | explicite |
| **3-SAT** | **72,0** | **explicite** |
| table de vérité | 99 864 | explicite |

**Statut.** `[CALCULÉ]` — `210/210` contrôles.

**La conséquence.** `3-SAT` n'est **pas** dans le régime comprimé. La loi de compression n'explique
donc **pas** `SAT`.

**Voir aussi.** II.14, II.16, 5.3.

---

## III.17 — Le coût de parité

**Définition.** Le nombre de transferts nécessaires pour trouver la « deuxième extrémité » d'un
chemin, dans un graphe de degré `≤ 2` décrit de façon explicite ou succincte.

**Dans la langue.** Le prix d'un argument de parité. Il vaut la **taille de l'espace**, pas la
taille de la description.

**Exemple mesuré** (cycle 23) :

| `n` | explicite | coût / bit | succinct | coût / bit |
|---|---|---|---|---|
| 10 | 9 | 0,12 | 1 023 | 13,8 |
| 15 | 14 | 0,18 | 32 767 | 414 |
| 20 | 19 | 0,23 | 1 048 575 | **12 483** |

Facteur à `n = 20` : **`55 188`**.

**Statut.** `[CALCULÉ]` — `130/130` contrôles.

**Voir aussi.** 5.4, VIII.6.

---

## III.18 — L'exactitude équilibrée

**Définition.** `(TPR + TNR) / 2` : la moyenne des taux de vrais positifs et de vrais négatifs.

**Dans la langue.** Le **pouvoir de tri** d'un classifieur, corrigé du déséquilibre des classes. Sa
valeur au hasard est **exactement `0,5`**.

**Exemple.** Un invariant **constant** donne toujours `0,5` : c'est le **témoin** de la métrique
(8.4).

**Statut.** `[DÉFINITION]`

**Voir aussi.** III.19, 8.4.

---

## III.19 — La p-valeur de permutation

**Définition.** La proportion de tirages aléatoires des étiquettes qui donnent une exactitude au
moins aussi bonne que celle observée.

**Dans la langue.** La **chance** qu'un résultat soit du hasard. En dessous de `0,05`, on parle de
signal.

**Exemple mesuré** (cycle 33). Aucun invariant ne passe :

| invariant | exactitude | `p` |
|---|---|---|
| grappes | 0,569 | **0,184** |
| occurrence max | 0,540 | 0,244 |
| gel à `k=16` | 0,538 | 0,289 |
| points de bord | 0,529 | 0,403 |
| `λ₂` | 0,518 | 0,423 |
| écart-type | 0,509 | 0,473 |
| littéraux purs | 0,508 | 0,358 |
| **témoin constant** | **0,500** | 1,000 |

**Statut.** `[CALCULÉ]` — `16/16` contrôles.

**Voir aussi.** III.18, 6.3.

---

## III.20 — La corrélation de rang

**Définition.** La corrélation de Spearman : celle des **rangs**, insensible aux échelles.

**Dans la langue.** « Quand l'un monte, l'autre monte-t-il ? » — sans supposer la forme de la
relation.

**Exemple.** Les huit familles testées ont donné des corrélations de `−0,95` à `+0,90` selon la
cellule : **aucune stabilité**, donc aucun signal (6.3).

**Statut.** `[DÉFINITION]`

**Attention.** Une corrélation qui **change de signe** quand on change le thermomètre n'est **pas**
une prédiction (8.1). C'est la leçon du cycle 29.

**Voir aussi.** 8.1, 6.3.

---

## III.21 — Le nombre de grappes `W` (récapitulatif)

**Définition.** Le nombre de composantes connexes du graphe des solutions (3.2).

**Les valeurs mesurées, et elles disent tout :**

| couche | `W` |
|---|---|
| `(x₁∨x₂)` | 1 |
| XOR sur `n = 2` | 2 |
| « exactement 2 sur 4 » | 6 = `C(4,2)` |
| « exactement `n/2` sur `n` » | `C(n, n/2) ≈ 2ⁿ/√n` |
| couches au bord (`n = 20`) | 1 (complexe quasi plein) |

**Statut.** `[DÉFINITION]` — et c'est la **seule** quantité qui relie la forme au coût (IV.1).

**Voir aussi.** 5.1, IV.1.

---

# LIVRE IV — LES ÉNONCÉS

*Quatorze énoncés, chacun avec son statut exact et sa portée. C'est le cœur du livre.*

---

## IV.1 — Le pont — **RÉFUTÉ**

> **Énoncé annoncé (cycle 13).** Soit `f : {0,1}ⁿ → {0,1}` calculée par un arbre de décision
> linéaire à `k` feuilles. Alors le nombre de grappes de `f⁻¹(1)` vérifie `W(f) ≤ 2^k`.
>
> **Statut : `[RÉFUTÉ]` (cycle 41).**

**Le contre-exemple, et il est élémentaire.** L'arbre de profondeur `2` (`k = 4` feuilles) :

```text
si  somme(x) ≤ 2 :
    si  −somme(x) ≤ −2 :   → 1        (c'est-à-dire somme(x) = 2)
    sinon :                → 0
sinon :                    → 0
```

accepte `S = {x : somme(x) = 2}`. Deux points de même poids sont à distance **paire**, donc
**jamais voisins** : chaque point est sa propre composante, et

```text
W = C(n, 2)
```

| `n` | 4 | 5 | 6 | **7** | 8 | 9 | 12 |
|---|---|---|---|---|---|---|---|
| `W = C(n,2)` | 6 | 10 | 15 | **21** | 28 | 36 | 66 |
| `2^k = 16` | tient | tient | tient | **FAUX** | **FAUX** | **FAUX** | **FAUX** |

> **Théorème.** Pour tout `k ≥ 4` et tout `N`, il existe `n` et un arbre à `k` feuilles dont
> l'ensemble accepté a au moins `N` composantes. **Donc aucune borne `W ≤ f(k)` ne peut tenir.**

**Ce que cela détruit.** Le pont était l'objet central : les cycles 13, 14, 16, 17, 18, 36, 38 et 41
reposaient dessus. **Neuf campagnes tombent ensemble.**

**Pourquoi il a tenu neuf campagnes.** Parce que les tests tiraient des arbres **au hasard** — et
un arbre aléatoire ne construit presque jamais `{somme = 2}`. **Il fallait construire, pas tirer.**

**Ce qui reste de l'énoncé.** Rien : l'énoncé est faux, et sa négation est un théorème.

**Ce qu'il dit.** Beaucoup de vallées ⇒ beaucoup de feuilles.

**Soutien.** `45 600` arbres testés (dont `43 200` à hyperplans **structurés**), `11 992`
demi-espaces, `5 694` cas exhaustifs en `n ≤ 4` : **zéro contre-exemple**.

**Statut.** `[CONJECTURE]`

### La version forte, et sa réfutation

Au cycle 36, j'ai proposé une **sur-enchère** : `W ≤ k` (sans l'exposant). Elle est **FAUSSE**.

**Le contre-exemple** (cycle 38), écrit à la main. La cellule acceptée est

```text
A·x ≥ 2   avec A = (2, 2, −1, −2, −2, 2)
B·x ≥ 0   avec B = (0, −2, 2, 1, 2, −1)
```

Elle contient **neuf points** du cube :

| point | `A·x` | `B·x` |
|---|---|---|
| `100000` | 2 | 0 |
| `100011` | 2 | 1 |
| `100101` | 2 | 0 |
| `101001` | 3 | 1 |
| `110010` | 2 | 0 |
| `110111` | 2 | 0 |
| `111000` | 3 | 0 |
| `111011` | 3 | 1 |
| `111101` | 3 | 0 |

Les `55` autres points du cube sont **dehors** (vérifié un par un). Et les distances entre ces neuf
points valent `2` ou `4` — **jamais `1`**. Donc **aucun n'est voisin d'un autre** : `W = 9`.

L'arbre a `k = 4` feuilles. **`W = 9 > k = 4` : `W ≤ k` est FAUX.**

**Mais `W = 9 ≤ 2⁴ = 16` : `W ≤ 2^k` SURVIT.**

**La leçon de méthode.** Le cycle 36 n'avait testé que `2 400` arbres à coefficients uniformes. Il
en fallait `43 200`, avec des hyperplans **structurés** (différences de deux points, sommes de
trois), pour trouver une feuille **déconnectée**. **Une conjecture non réfutée n'est pas une
conjecture vérifiée.**

**La portée, et c'est la vraie réponse.** Supposé prouvé, le pont donne `k ≥ log₂ C(n, n/2) ≈ n` —
une borne **linéaire** — mais pour les **arbres de décision linéaires**. Pour les **circuits** :
**rien**.

> **Le pont ne casse pas par sa borne : il casse par son modèle.**

**Voir aussi.** IV.2, IV.3, II.12, II.13, V.15.

---

## IV.2 — Le lemme du demi-espace

> **Énoncé.** Pour tout `w ∈ Rⁿ` et tout `t ∈ R`, l'ensemble `{x ∈ {0,1}ⁿ : w·x ≤ t}` est connexe
> dans le graphe du cube.

**Ce qu'il dit.** Une question linéaire ne coupe pas le cube.

**Soutien.** `11 992` cas aléatoires (`n = 3..6`), `5 694` cas **exhaustifs** (`n = 3, 4`, poids
`[−2,2]`) : **zéro déconnexion**.

**Statut.** `[CONJECTURE]` — mais **exhaustif en petite dimension**.

**Ce qu'il répare, et ce qu'il ne répare pas.** L'argument du cycle 13 (« feuille convexe donc
connexe ») était un **saut** : la connexité dans `Rⁿ` n'est pas la connexité dans le cube. Le lemme
est exactement le fait manquant — **pour les demi-espaces**.

**Mais pour un convexe quelconque, c'est FAUX.** Contre-exemple en deux lignes :
`{|x−y| ≤ 0,5}` est convexe (intersection de deux demi-espaces), et ses points du cube sont
`(0,0)` et `(1,1)` — **deux composantes, non connexes**.

> **Une feuille d'arbre de décision est convexe, mais elle peut être déconnectée au cube.** C'est
> précisément ce qui tue `W ≤ k` (IV.1).

**Voir aussi.** II.20, IV.1.

---

## IV.3 — La borne d'arrangement

> **Énoncé.** `k` hyperplans en dimension `n` découpent l'espace en au plus `Σ_{i≤n} C(k,i)`
> régions.

**Ce qu'elle dit.** Pour `k ≤ n`, la capacité vaut `2^k` ; au-delà, elle croît comme `kⁿ/n!`, donc
**beaucoup plus lentement** que `2^k`.

**Exemple.** `k = 10`, `n = 2` : `56` régions, contre `1 024` si chaque question doublait.

**Statut.** `[CALCULÉ]` — vérifié en arithmétique entière (cycle 16).

**La conséquence.** Le pont est **logarithmique** en petite dimension et **s'effondre** dès que
l'arbre est plus profond que la dimension.

**Voir aussi.** 5.2, II.11.

---

## IV.4 — Le lemme de comptage

> **Énoncé.** Un invariant qui prend `C` valeurs distinctes ne peut pas distinguer `C+1` instances
> deux à deux.

**Ce qu'il dit.** Un invariant **court** ne reconnaît pas une instance **longue**.

**Statut.** `[DÉMONTRÉ]` — c'est un lemme d'injection, cinq lignes.

**Ce qu'il tue.** Tout « décodeur topologique » qui prétend décider `SAT` en lisant `β₀, β₁` : avec
`C` valeurs, il ne peut pas séparer `2ⁿ` instances dès que `2ⁿ > C`. **(Cycle 20 : `771/771`
contrôles.)**

**Voir aussi.** 6.1, 6.3.

---

## IV.5 — La contractilité du complexe quasi plein

> **Énoncé.** Si le graphe des points contient un sommet adjacent à tous les autres, le complexe de
> drapeau est un **cône**, donc **contractile**, donc `β = (1,0,0)`.

**Ce qu'il dit.** Un invariant topologique **s'effondre** quand le complexe est trop plein.

**Statut.** `[DÉMONTRÉ]` — un cône est contractile, c'est un fait classique.

**Ce qu'il tue.** Le décodeur topologique de V9 : `β₁` forcé à `2`, `β₂` codé en dur, et le
complexe **quasi plein** (dimension `6` à `8`) au bord. **L'invariant s'effondre exactement dans le
régime où le problème est difficile.**

**Voir aussi.** II.8, 6.1.

---

## IV.6 — Les trois régimes du pont

> **Énoncé.** La borne du pont est **linéaire** en dimension `1`, **polynomiale** en dimension
> fixée, et **logarithmique** seulement tant que `k ≤ n`.

**Ce qu'il dit.** Le pont n'est **pas** logarithmique en général. C'était l'espoir du début, et il
est faux.

**Statut.** `[CALCULÉ]` — `242/242` contrôles (cycle 16).

**Voir aussi.** IV.3, 6.2.

---

## IV.7 — La grille serrée

> **Énoncé.** La grille réalise l'égalité `W = Σ_{i≤n} C(k,i)`, et le facteur `n/(n!)^{1/n}` tend
> vers `e`.

**Ce qu'il dit.** La borne du pont est **atteinte** : il n'y a pas de marge cachée. Et le facteur
qui la sépare de la borne idéale vaut `e ≈ 2,718`.

**Statut.** `[CALCULÉ]` — vérifié pour toute taille, en arithmétique entière (cycles 17-18).

**Voir aussi.** II.10, IV.3.

---

## IV.8 — Le registre de compression

> **Énoncé.** Le coût d'une recherche est la **taille de l'espace**, et cette taille peut être
> exponentiellement plus grande que sa **description**.

**Ce qu'il dit.** Ce n'est pas la dimension qui est exponentielle : c'est l'espace qui est
exponentiellement plus grand que sa description.

**Statut.** `[CALCULÉ]` — `210/210` contrôles (cycle 24), et `130/130` (cycle 23).

**La conséquence contre-intuitive.** `3-SAT` **n'est pas** dans le régime comprimé : `ρ = 72`.
**La loi de compression n'explique donc pas `SAT`.**

**Voir aussi.** III.16, III.17, 5.3.

---

## IV.9 — La parité et le coût

> **Énoncé.** Le même argument de parité coûte `n−1` transferts sur une description **explicite** et
> `2ⁿ−1` sur une description **succincte**.

**Ce qu'il dit.** Même invariant, même garantie, même algorithme — **seule la compression a
changé**.

**Statut.** `[CALCULÉ]` — `130/130` contrôles (cycle 23).

**Voir aussi.** III.17, 5.4.

---

## IV.10 — Les deux bords

> **Énoncé.** La couche possède **deux** bords distincts : celui où elle devient **impossible**
> (`δ ≈ 4,45`) et celui où elle devient **visqueuse** (`δ ≈ 5,5`).

**Ce qu'il dit.** Le centre n'est pas un point : c'est une **bande à deux bords**. Et la difficulté
vit au **second**.

**Statut.** `[CALCULÉ]` — **deux protocoles différents, deux graines** (cycle 26).

**L'analogie.** Un verre de spin se fige **avant** de devenir impossible : transition dynamique
avant transition thermodynamique.

**Voir aussi.** 4.5, VIII.1.

---

## IV.11 — Le recul du bord

> **Énoncé annoncé.** `δ_imp(n)` décroît de `0,54` entre `n = 8` et `n = 20`.

**Statut.** **`[RÉTRACTÉ]`**

**Ce qui est arrivé.** Le cycle 35 a remesuré le **même** bord : `4,478` contre `4,729` — écart
`0,25`, cinq fois l'erreur annoncée. **L'erreur réelle est `±0,25`.**

**Ce qu'il faudrait.** `n ≥ 40`, `≥ 10` valeurs, `≥ 400` couches par point.

**Voir aussi.** 4.4, 8.3, V.12.

---

## IV.12 — L'absence d'espèces

> **Énoncé.** Sur `57` espaces de solutions décrits par cinq traits exacts, il y a **`55` formes
> distinctes**.

**Ce qu'il dit.** Les espaces de solutions n'ont pas d'**espèces** : ils ont des **individus**.

**Statut.** `[CALCULÉ]` — `228/228` contrôles (cycle 37).

**La conséquence.** Un invariant qui prédit doit s'appuyer sur une **régularité**. S'il n'y a pas de
forme récurrente, il n'y a **rien à quoi accrocher la prédiction**. **Le matériau n'a pas de grain.**

**La tension.** Assez fin pour distinguer ⇒ trop fin pour classer ; assez grossier pour classer ⇒
trop grossier pour prédire.

**Voir aussi.** 6.2, VIII.9.

---

## IV.13 — Le théorème de l'impair (Nash)

> **Énoncé (classique).** Pour un jeu générique, le nombre d'équilibres de Nash est **impair**.

**Ce qu'il dit.** La parité garantit l'**existence** d'un équilibre, sans le construire.

**Statut.** `[DÉMONTRÉ]` — **hors de ce livre** ; cité comme exemple de parité.

**Ce que le livre en fait.** C'est le même argument que 5.4 : un objet impair en garantit un autre.
Et la même question : **combien coûte de le trouver ?**

**Voir aussi.** 5.4, VIII.5.

---

## IV.14 — Le lemme des poignées de main

> **Énoncé (classique).** Dans tout graphe fini, le nombre de sommets de degré impair est **pair**.

**Statut.** `[DÉMONTRÉ]` — deux lignes : la somme des degrés vaut `2 ×` le nombre d'arêtes, donc
est paire.

**Ce que le livre en fait.** C'est l'ancêtre de tous les arguments de parité du Livre VIII, et le
cœur de l'étude 4 du Livre I.

**Voir aussi.** 5.4, VIII.1.

---

# LIVRE V — LE REGISTRE DES RÉFUTATIONS

*Tout ce qui est mort, et de quoi. Un livre qui ne tient pas ce registre ne vaut rien.*

---

## V.1 — Le décodeur topologique, tué par le comptage

**Ce qui était annoncé.** Un décodeur qui lit `β₀, β₁, β₂` du complexe de la couche et **décide**
`SAT`.

**Ce qui l'a tué.** Le **lemme de comptage** (IV.4) : un invariant à `C` valeurs ne sépare pas
`2ⁿ` instances.

**La mesure.** `771/771` contrôles (cycle 20). Et dans le code de V9 : `β₁` **forcé** à `2` dès
quatre sommets, `β₂` **codé en dur** à `0`.

**Statut.** `[RÉFUTÉ]`

**La leçon.** Un invariant **court** ne reconnaît pas une instance **longue**. Ce n'est pas une
question de choix d'invariant : c'est un **théorème**.

---

## V.2 — Le décodeur topologique, tué par la contractilité

**Ce qui était annoncé.** Le même, mais avec un complexe plus riche.

**Ce qui l'a tué.** Au bord, les complexes de drapeau sont **quasi pleins** (simplexes de dimension
`6` à `8` pour `n = 20`), donc **contractiles**, donc `β = (1,0,0)` **toujours** (IV.5).

**La mesure.** `4 000/4 000` contrôles, `4` signatures seulement sur `2 000` couches, `3` collisions
mixtes (cycle 22).

**Statut.** `[RÉFUTÉ]`

**La leçon.** **L'invariant s'effondre exactement dans le régime où le problème est difficile.**

---

## V.3 — La loi 1 (Vietoris-Rips à `ε = 1`)

**Ce qui était annoncé.** La « loi 1 » des travaux V9 : le statut `TRIVIAL`/`OBSTRUCTED` par
`β₁, β₂` du complexe de Vietoris-Rips décide la satisfiabilité.

**La mesure.** Cycle 21 : `9` valeurs distinctes sur `256` formules, **`0`** collision mixte. Mais
`255` formules sur `256` sont **satisfiables** : la population est dégénérée.

**Cycle 22, sur une vraie population.** `n = 4`, `2 000` couches, `641` calmables / `1359`
impossibles : **`4` signatures**, **`3` collisions mixtes**.

**Statut.** `[RÉFUTÉ]`

---

## V.4 — La loi 2 (gap de Hodge)

**Ce qui était annoncé.** Le gap spectral du laplacien de Hodge (III.11) décide la satisfiabilité.

**La mesure.** `7` valeurs distinctes sur `256` formules, `1` collision mixte (cycle 21).

**Statut.** `[NI CONFIRMÉ NI RÉFUTÉ]` — c'est la seule des quatre lois qui n'a jamais été testée
sur une vraie population. **Elle reste ouverte**, et c'est le seul reste des travaux V9.

---

## V.5 — La loi 3 (entropie des barres)

**La mesure.** `13` valeurs distinctes, `1` collision mixte (cycle 21).

**Statut.** `[RÉFUTÉ]` — une seule collision suffit à tuer un décodeur.

---

## V.6 — La loi 4 (moteur de résolution)

**Ce qui était annoncé.** Un moteur de résolution dans le noyau portfolio.

**Ce qui a été trouvé.** **Toutes les méthodes sont `pass`.** La classe existe, elle ne fait rien.

**Statut.** `[VIDE]`

**La leçon.** Un fichier qui porte un nom n'est pas un algorithme.

---

## V.7 — Le backbone prédictif

**Ce qui était annoncé.** À épaisseur fixée, le gel (3.5) prédit la difficulté : corrélations
`+0,12` à `+0,38` (cycle 27).

**Ce qui l'a tué.** Le **second thermomètre** (8.1) : avec le protocole perturbation → retour, les
corrélations deviennent **négatives** (`−0,95`, `−0,90`, `−0,71`).

**Statut.** `[FRAGILE]` — puis `[RÉFUTÉ EN GRAND]` (cycle 32 : `2/8` et `2/10` à `n = 16..20`).

**La leçon.** Une corrélation qui change de signe quand on change le thermomètre n'est pas une
prédiction.

---

## V.8 — Les six invariants locaux

**Les six.** Épaisseur, écart-type des occurrences, points de bord, littéraux purs, gel à `k = 16`,
occurrence maximale.

**La mesure.** Tamis à deux thermomètres, six cellules (cycle 30) : **`0` à `2` cellules
concordantes sur `6`**.

**Statut.** `[RÉFUTÉ]` — les six.

---

## V.9 — La connectivité `λ₂`

**Ce qui était annoncé.** `λ₂` corrèle **négativement** avec la difficulté (une couche bien
connectée se mélange vite).

**La mesure.** Prédiction écrite **d'avance**, deux graines (cycle 32) : **`6/15`** puis **`4/14`**,
seuil exigé `2/3`.

**Statut.** `[RÉFUTÉ]`

---

## V.10 — Les grappes en grand

**Ce qui était annoncé.** Le nombre de grappes (3.2) prédit, et cela tient à `n = 16..20`.

**La mesure.** `8/15` puis `9/15` à `n = 10..14` — puis **`2/8`** et **`2/10`** à `n = 16..20`.

**Statut.** `[RÉFUTÉ EN GRAND]`

**La leçon.** Le survivant du cycle 31 était une **illusion de petite taille**.

---

## V.11 — La classification

**Ce qui était annoncé.** À défaut de corréler, un invariant peut **classer** (séparer grossièrement
le tiers dur).

**La mesure.** `161` couches, séparation entraînement/test, seuil choisi sur l'entraînement, **test
de permutation** (cycle 33) : exactitudes de `0,500` à `0,569`, **`p` de `0,184` à `1,000`**.

**Statut.** `[RÉFUTÉ]` — aucun classifieur significatif.

**La leçon.** Ni corrélation, ni classification. **La difficulté ne se lit pas depuis la couche.**

---

## V.12 — Le recul du bord

**Ce qui était annoncé.** Recul de `0,54`, « dix fois l'erreur d'échantillonnage » (cycle 34).

**Ce qui l'a tué.** La remesure du **même** bord (cycle 35) : `4,478` contre `4,729` — écart `0,25`.

**Statut.** **`[RÉTRACTÉ]`**

**La leçon.** L'erreur type sur un taux vaut `0,5/√k` et la bissection la propage. **Mes barres
d'erreur étaient cinq fois trop courtes.**

---

## V.13 — Le lemme 5 du théorème V9

**Ce qui était annoncé.** « Distinguer `β₁ = 2` de `β₁ = 0` serait QMA-difficile, donc `P = NP`. »

**Ce qui ne va pas.** C'est **circulaire** : la dureté est **supposée**, et `QMA ⊆ P` n'implique
pas `P = NP`.

**Statut.** `[RÉFUTÉ]` — par la logique, sans calcul.

---

## V.14 — Le registre des fautes d'instrument

*Huit fautes, toutes commises, toutes conservées. C'est la partie du livre qui sert le plus.*

| # | faute | ce qu'elle fait | cycle |
|---|---|---|---|
| 1 | **la tautologie** | un contrôle qui simule la vérification (`or True`) | 16, 22 |
| 2 | **le comptage des points libres** | `#SAT` oublie les points hors triangles | 27 |
| 3 | **la monotonie pas à pas** | exiger le monotone là où il n'y a qu'une tendance | 24, **34** |
| 4 | **le tirage neuf** | revérifier un encadrement avec d'autres échantillons | 34 |
| 5 | **la tolérance numérique** | confondre erreur d'arrondi et erreur de maths | 32 |
| 6 | **l'énoncé faux** | affirmer qu'un point pur est figé | 30 |
| 7 | **l'échantillonneur qui mesure sa faiblesse** | chercher des solutions par recherche locale et conclure sur le gel | 29 |
| 8 | **la cible sur-estimée** | fixer un nombre de contrôles supposant que toutes les cellules survivent | 29, 30 |

> **Ces huit fautes sont dans le livre pour être évitées, pas pour être excusées.**

---

## V.18 — Le pont lui-même

**Ce qui était annoncé.** `W ≤ 2^k` : le nombre de vallées minore le logarithme du nombre de
feuilles. **C'était l'objet central du programme** (cycles 13 à 18).

**Ce qui l'a tué.** L'arbre de profondeur `2` qui accepte `{somme(x) = 2}` : `k = 4` feuilles,
`W = C(n,2)`. À `n = 7`, `W = 21 > 16 = 2^k`.

**Statut.** **`[RÉFUTÉ]`** — et avec lui, les cycles 13, 14, 16, 17, 18.

**La leçon, et c'est la plus chère du livre.** Les tests tiraient des arbres **au hasard**. Un arbre
aléatoire ne construit presque jamais `{somme = 2}`. **Il fallait construire, pas tirer.**

> **Le hasard ne trouve pas les contre-exemples structurés.** `45 600` arbres aléatoires n'ont pas
> vu ce qu'un arbre écrit à la main donne en trois lignes.

---

## V.15 — Le pont fort `W ≤ k`

**Ce qui était annoncé.** Une version renforcée du pont, sans exposant : `W ≤ k` (cycle 36).

**Ce qui l'a tué.** Un contre-exemple **explicite** (cycle 38) : une cellule convexe contenant
**neuf points isolés** du cube, atteinte par un arbre à **quatre feuilles**. `W = 9 > k = 4`.

**Statut.** **`[RÉFUTÉ]`** — et la version d'origine, `W ≤ 2^k`, **survit**.

**La leçon.** `2 400` arbres ne suffisaient pas ; il en fallait `43 200`, avec des hyperplans
**structurés**. **Une conjecture non réfutée n'est pas une conjecture vérifiée.**

---

## V.16 — La loi 2 (gap de Hodge)

**Ce qui était annoncé.** Le gap spectral de Hodge sépare la satisfiabilité.

**Ce qui l'a tuée.** Un balayage à `n = 4, 5, 6` et `δ = 3,0 .. 5,0` : **une collision mixte à
chaque point**. Et une raison structurelle : au seuil, le graphe de co-occurrence est **complet**,
donc `λ₂` est **constant** — l'invariant est **aveugle**.

**Statut.** **`[RÉFUTÉ]`** — et avec elle, **le dossier V9 est entièrement clos** : quatre lois, une
vide (`pass`), un lemme circulaire.

---

## V.17 — Le registre des fautes, neuvième entrée

| # | faute | ce qu'elle fait | cycle |
|---|---|---|---|
| 9 | **la population dégénérée** | tester un invariant sur une population où une seule classe existe — aucune collision n'est alors possible, et le verdict est **vide** | 21, **39** |

**C'est la faute la plus vicieuse du livre**, parce qu'elle produit un **succès**. Au cycle 39, la
loi 2 a « survécu » avec `2 000` couches calmables et `0` impossible : le test ne pouvait rien
trouver. Le contrôle ajouté — *la classe minoritaire doit dépasser `20 %`* — est devenu obligatoire.

---

# LIVRE VI — ÉTUDES DE CAS SUPPLÉMENTAIRES

*Neuf cas de plus. Les sept premiers sont dans le Livre I (chapitre 7).*

---

## VI.8 — La grille et les quatre feuilles

**L'objet.** Dans le plan, deux droites en position générale.

**Calcul à la main.** Elles se coupent en un point et découpent le plan en **quatre** régions :
`1 + 2 + 1 = 4 = Σ_{i≤2} C(2,i)`.

**Ce que ça dit.** Avec `k = 2` questions en dimension `2`, on distingue **exactement** `2^2 = 4`
régions : la borne est **atteinte**. C'est le cas `k ≤ n`, où la borne est logarithmique.

**Le contraste.** Avec `k = 10` questions en dimension `2`, on distingue `56` régions, pas `1 024`.
**Le pont s'effondre.**

**Statut.** `[CALCULÉ]` (cycles 17-18).

---

## VI.9 — Le graphe des transferts sur `N = 3`

**L'objet.** Les triplets d'entiers positifs de somme `3` : `(3,0,0)`, `(2,1,0)`, `(1,1,1)` et
leurs permutations.

**Calcul à la main.** Nombre de triplets : `C(N+2, 2) = C(5,2) = 10`.

**Les gestes.** Un transfert déplace une unité d'une composante à une autre : `(3,0,0) → (2,1,0)`.

**La mesure.** Description : `⌈log₂3⌉ = 2` bits. Espace : `10` sommets. Donc `ρ = 2 / log₂10 ≈
0,60` — régime **constant**, comme mesuré (`0,537` pour `n` grand).

**La leçon.** Un graphe **explicite** a une description linéaire en son nombre de sommets — ici,
c'est l'entier `N` qui est court, et l'espace qui est quadratique. D'où `ρ` **constant**.

**Statut.** `[CALCULÉ]`

---

## VI.10 — Le complexe de drapeau de quatre triangles

**L'objet.** Quatre points, tous mutuellement reliés par les triangles.

**Calcul à la main.** Le graphe est **complet** (`K₄`). Le complexe de drapeau contient donc le
simplexe plein de dimension `3` (le tétraèdre). Un simplexe plein est **contractile** :
`β = (1,0,0)`.

**La conséquence.** Aucun trou, aucune cavité. **L'invariant topologique ne voit rien.**

**La leçon.** C'est exactement ce qui arrive aux couches réelles au bord : les complexes sont
quasi pleins (dimension `6` à `8`), donc contractiles. **Le décodeur topologique meurt là** (V.2).

**Statut.** `[CALCULÉ]`

---

## VI.11 — La couche au bord visqueux

**L'objet.** `n = 16`, `δ = 5,5`, soit `m = 88` triangles.

**Ce qu'on observe.** Presque toutes les couches sont **impossibles** (le bord d'impossibilité est à
`4,45`). Mais celles qui sont **encore calmables** résistent **très longtemps** : c'est le **bord de
viscosité** (4.2).

**Le nombre.** Le pic du temps de relaxation est à `δ ≈ 5,5`, soit **un cran au-dessus** du bord
d'impossibilité.

**La leçon.** **La difficulté vit au bord du fluide, pas au bord du possible.** C'est la découverte
centrale du programme (cycle 26), et la seule confirmée par **deux protocoles**.

**Statut.** `[CALCULÉ]`

---

## VI.12 — Le chemin succinct

**L'objet.** Le même chemin `1—2—…—n`, mais décrit par un **petit programme** : « `succ(i) = i+1`
pour `i < 2ⁿ−1` ».

**Calcul à la main.** Description : `n` bits (le compteur). Espace : `2ⁿ` sommets. Course depuis
`0` : `2ⁿ − 1` transferts.

**La comparaison.**

| description | espace | course | coût / bit |
|---|---|---|---|
| explicite (`n` arêtes) | `n` | `n−1` | `≈ 1` |
| succincte (`n` bits) | `2ⁿ` | `2ⁿ−1` | `≈ 2ⁿ/n` |

**La leçon.** **Même principe, même algorithme, coût changé par la seule compression.** À `n = 20`,
facteur **`55 188`** (III.17).

**Statut.** `[CALCULÉ]`

---

## VI.13 — Les 256 formules

**L'objet.** Toutes les formules à trois points, une par clause possible (il y en a `8` par
variable, donc `2⁸ = 256` formules).

**Ce qu'on y mesure** (cycle 21) : les quatre lois des travaux V9.

| loi | valeurs distinctes | collisions mixtes |
|---|---|---|
| 1 — `β` à `ε = 1` | 9 | **0** |
| 2 — `λ₂` de Hodge | 7 | 1 |
| 3 — entropie des barres | 13 | 1 |
| 4 — résolution | — | `pass` (vide) |

**La leçon, et elle est de méthode.** `255` formules sur `256` sont **satisfiables** : la population
est **dégénérée**, et l'absence de collision ne prouve rien. **Il faut une vraie population**
(cycle 22), et là la loi 1 tombe.

**Statut.** `[CALCULÉ]`

---

## VI.14 — La couche impossible

**L'objet.** `n = 1`, `{x=1}` et `{x=0}`.

**Calcul à la main.** `S = ∅`.

**Le piège, et il a été commis deux fois.** Lancer une course sur cette couche : elle ne trouve
jamais rien et **atteint le plafond**. Le « temps » mesuré est **le plafond**, pas une relaxation.

> **Un temps de relaxation n'existe que si le système peut relaxer.**

**La leçon.** Mélanger « impossible » et « lent » fait mesurer son propre instrument.

**Statut.** `[CALCULÉ]` — et c'est une **faute conservée** (V.14, faute 7).

---

## VI.15 — Le gel d'une couche concrète

**L'objet.** `S = {110, 111}` sur `n = 3`.

**Calcul à la main.**
- `x₁` vaut `1` dans les deux → **figé** ;
- `x₂` vaut `1` dans les deux → **figé** ;
- `x₃` vaut `0` puis `1` → **libre**.

Gel `= 2/3 ≈ 0,67`. Grappes : `110—111` voisines → `W = 1`. Diamètre `= 1`.

**La lecture par échantillonnage.** Avec `k = 1` solution tirée, **tout** paraît figé (gel `= 1`) :
c'est le défaut du cycle 28. Avec `k = 16`, on retrouve le gel exact (sur `n ≤ 14`).

**Statut.** `[CALCULÉ]`

---

## VI.16 — « Exactement 2 sur 5 »

**L'objet.** `n = 5`, la fonction qui accepte les affectations de poids exactement `2`.

**Calcul à la main.** `|S| = C(5,2) = 10`. Deux points de même poids diffèrent par un nombre
**pair** de coordonnées, donc **jamais** `1` → **`10` grappes isolées**, `W = 10`.

**Le pont.** `k ≥ 10`. Et la généralisation `C(n, n/2) ≈ 2ⁿ/√n` donne l'exponentiel.

**La leçon.** C'est l'exemple qui montre que le pont **n'est pas vide** : il donne de vraies bornes
exponentielles — dans son modèle.

**Statut.** `[CALCULÉ]`

---

# LIVRE VII — LA MÉTHODE COMPLÈTE

*Le Livre I donnait cinq règles. En voici sept de plus. C'est ce chapitre qui a détruit deux
résultats du programme.*

---

## VII.1 — Le contrôle croisé

**Règle.** Un même nombre est calculé par **deux algorithmes sans rapport**, et l'on exige
l'égalité.

**Exemple.** `β₀` par le rang sur `F₂`, et `β₀` par un parcours en largeur (cycle 22).

**Pourquoi.** Un contrôle qui réutilise le même code ne contrôle rien.

---

## VII.2 — L'invariance par permutation

**Règle.** Toute mesure est recalculée après une **permutation aléatoire des points** ; elle doit
être identique.

**Pourquoi.** Une mesure qui dépend des **noms** n'est pas une mesure de la couche. Et c'est un
contrôle **exact**, donc sans tolérance — sauf numérique (V.14, faute 5).

---

## VII.3 — Le témoin constant

**Règle.** Un invariant **constant** est inclus dans toute batterie ; son exactitude équilibrée doit
valoir **exactement `0,5`**.

**Pourquoi.** C'est un contrôle du **mètre**. Au cycle 33, le témoin a donné `0,500` : la métrique
était juste, et elle disait bien que « ne rien savoir » vaut `0,5`.

---

## VII.4 — La taille d'échantillon

**Règle.** Pour un taux voisin de `0,5`, l'erreur type vaut `0,5/√k` pour `k` couches. On la
**calcule** et on la **publie**.

| `k` | erreur type |
|---|---|
| 40 | 0,079 |
| 100 | 0,050 |
| 400 | 0,025 |
| 1 000 | 0,016 |

**Pourquoi.** Le cycle 34 a annoncé `±0,05` avec `100` couches ; la réalité était `±0,25`.
**Cinq fois trop court** (V.12).

---

## VII.5 — La bissection et sa propagation

**Règle.** Une bissection **propage** l'erreur de chaque évaluation : l'erreur sur le bord n'est pas
celle sur le taux, elle est **amplifiée**.

**Pourquoi.** C'est la cause exacte de la rétractation du cycle 34.

---

## VII.6 — Le test de permutation

**Règle.** Toute affirmation de signal est testée contre une distribution nulle obtenue en
**mélangeant les étiquettes** (`200` tirages), et l'on publie la **`p`-valeur**.

**Pourquoi.** Au cycle 33, le meilleur classifieur donnait `0,569` — et `p = 0,184`. Sans le test,
on aurait annoncé un résultat.

---

## VII.7 — La reproductibilité

**Règle.** Chaque campagne est **rejouable** en une commande, avec sa graine, ses empreintes
`sha256` et son code de sortie. Les échecs sont **conservés** sous un nom qui le dit
(`RESULTATS-ECHEC-01.txt`).

**Pourquoi.** Un résultat qu'on ne peut pas rejouer n'est pas un résultat : c'est une affirmation.

---

## VII.8 — La règle des étiquettes

**Règle.** Aucune phrase sans étiquette : `[DÉFINITION]`, `[DÉMONTRÉ]`, `[CALCULÉ]`,
`[CONJECTURE]`, `[RÉFUTÉ]`, `[RÉTRACTÉ]`.

**Pourquoi.** C'est la seule chose qui empêche un livre de recherche de devenir un roman.

---

## VII.9 — Le critère de survie d'un résultat

*Un résultat ne survit que s'il passe les six épreuves :*

1. **contrôle croisé** (VII.1) ;
2. **invariance par permutation** (VII.2) ;
3. **deux thermomètres** (Livre I, 8.1) ;
4. **hors échantillon** (Livre I, 8.2) ;
5. **erreur type calculée** (VII.4) ;
6. **test de permutation** (VII.6).

**Ce que ça coûte.** Les neuf familles d'invariants ont passé les épreuves 1, 2, 5, 6 — et sont
tombées aux épreuves 3 et 4. **C'est le prix, et il est juste.**

---

# LIVRE VIII — LES LIENS TRANSDISCIPLINAIRES

*Dix ponts vers d'autres disciplines. Chacun est un pont de **structure**, pas une métaphore.*

---

## VIII.1 — Les verres de spin

**Le lien.** Un verre de spin est un système où les contraintes sont **frustrées** : on ne peut pas
les satisfaire toutes, et le paysage d'énergie est **morcelé en vallées**.

**Ce que la langue en prend.** Le **gel** (3.5) est l'ordre du verre ; les **grappes** (3.2) sont
les vallées ; le **temps de relaxation** (3.6) est le temps de sortie d'une vallée.

**Ce que la langue en rend.** La découverte des **deux bords** (4.5) : un verre se fige **avant** de
devenir impossible. Transition **dynamique** avant transition **thermodynamique**. C'est exactement
ce que la mesure a trouvé : `δ_visc ≈ 5,5` **au-delà** de `δ_imp ≈ 4,45`.

**Statut.** `[CALCULÉ]` — deux protocoles, deux graines.

---

## VIII.2 — La percolation

**Le lien.** Dans la percolation, on ajoute des liens au hasard ; à un seuil `p_c`, un **amas
infini** apparaît.

**Ce que la langue en prend.** L'idée qu'un **seuil net** existe, et qu'il dépend de la
**dimension** et de la **taille**.

**Ce que la langue en rend.** Le **bord recule** quand `n` grandit — mais sa valeur n'est pas
établie (IV.11). Et la leçon : à taille finie, le seuil **apparent** n'est pas le seuil
asymptotique.

**Statut.** `[ANALOGIE]` — le seuil existe, mais n'est pas mesuré avec précision suffisante.

---

## VIII.3 — Le jamming (blocage des grains)

**Le lien.** Un empilement de grains se **bloque** à une densité critique : au-delà, il ne peut plus
couler.

**Ce que la langue en prend.** Le mot **visqueux** (4.2) : la couche ne devient pas impossible, elle
devient **pâteuse**. La recherche s'y enlise sans être arrêtée par une impossibilité.

**Ce que la langue en rend.** La distinction entre **impossible** et **lent** — qui est le cœur du
Livre IV.10, et la source de deux fautes d'instrument (V.14, faute 7).

**Statut.** `[ANALOGIE]`

---

## VIII.4 — Le repliement des protéines

**Le lien.** Une protéine a un nombre astronomique de conformations et trouve sa forme native en un
temps raisonnable. C'est le **paradoxe de Levinthal**.

**Ce que la langue en prend.** L'idée d'un **paysage en entonnoir** : toutes les vallées mènent au
fond. Et son contraire : un paysage **morcelé**, où l'on reste coincé.

**Ce que la langue en rend.** Le **noyau dur** (III.15) : la fraction de couches calmables que la
recherche ne calme pas. C'est l'équivalent du **mauvais replieur**.

**Statut.** `[ANALOGIE]`

---

## VIII.5 — L'impair de Nash

**Le lien.** Pour un jeu générique, le nombre d'équilibres de Nash est **impair** (IV.13) : la
parité garantit l'existence sans construire.

**Ce que la langue en prend.** Le **geste** : un objet impair en garantit un autre.

**Ce que la langue en rend.** La question du **coût** : combien de transferts pour trouver le
second ? C'est exactement la question de la parité (5.4) et de `PPA` (VIII.6).

**Statut.** `[DÉMONTRÉ]` (hors de ce livre) — le lien est structurel.

---

## VIII.6 — `PPA` et `PPAD`

**Le lien.** `PPA` est la classe des problèmes dont l'existence est garantie par la **parité** ;
`PPAD` celle garantie par un **argument de point fixe**.

**Ce que la langue en prend.** Le mot **« deuxième extrémité »** : dans un graphe où tous les
sommets ont degré `2` sauf un, il existe un autre sommet de degré impair.

**Ce que la langue en rend, et c'est le résultat du cycle 23.** Le **coût** de cet argument est la
**taille de l'espace** :

| régime | coût |
|---|---|
| explicite (`n` bits) | `n−1` |
| succinct (`n` bits, `2ⁿ` sommets) | `2ⁿ−1` |

**Même invariant, même garantie, même algorithme — seule la compression a changé.** À `n = 20`,
facteur `55 188`.

**Statut.** `[CALCULÉ]`

---

## VIII.7 — La compression en physique

**Le lien.** Un **hamiltonien local** décrit `2ⁿ` états avec `n` paramètres. C'est le régime
**succinct** par excellence (II.16).

**Ce que la langue en prend.** Le **ratio** `ρ = d/log₂N` (III.16) : combien de bits de description
par bit d'espace.

**Ce que la langue en rend.** La mesure du cycle 24 : le hamiltonien local a `ρ = 8` (**constant**),
la grille `ρ = 0,167` (**succinct**), mais **`3-SAT` a `ρ = 72`** (**explicite**).

**La conséquence, et elle est la plus importante du livre.** Réduire `3-SAT` à un hamiltonien local
serait **faire passer `SAT` dans le régime où la loi mord**. C'est structurellement la bonne
direction — et c'est ce que la démarche t-J visait. Ce qui manquait n'est pas l'idée : c'est la
**preuve de la réduction**.

**Statut.** `[CALCULÉ]`

---

## VIII.8 — La criticité

**Le lien.** Près d'une transition de phase, le système **ralentit** (*critical slowing down*).

**Ce que la langue en prend.** Le **temps de relaxation** (3.6) comme thermomètre.

**Ce que la langue en rend.** Le **pic** du temps de relaxation au bord de viscosité (4.2), mesuré
deux fois. Et une **non-mesure** : l'**exposant** n'est pas identifiable à cette échelle (IV.11).

**Statut.** `[CALCULÉ]` pour le pic ; `[NON MESURÉ]` pour l'exposant.

---

## VIII.9 — La botanique et les espèces

**Le lien.** En biologie, décrire, c'est **classer** : trouver des espèces.

**Ce que la langue en prend.** La **signature** d'un espace de solutions (III.21, 3.2-3.5) : cinq
traits exacts.

**Ce que la langue en rend, et c'est une réponse négative.** `57` espaces décrits, **`55` formes
distinctes** (IV.12). **Il n'y a presque pas d'espèces.**

**La conséquence.** Un invariant qui prédit doit s'appuyer sur une **régularité**. S'il n'y a pas de
forme récurrente, il n'y a **rien à quoi accrocher la prédiction**. **Le matériau n'a pas de grain.**

**Statut.** `[CALCULÉ]`

---

## VIII.10 — La barrière des preuves naturelles

**Le lien.** Razborov et Rudich ont montré qu'une **propriété** à la fois **large** (satisfaite par
beaucoup de fonctions) et **constructive** (calculable en temps polynomial) ne peut pas être un
témoin de borne inférieure — sous des hypothèses de cryptographie.

**Ce que la langue en rend.** Ce livre a **mesuré** cette barrière de l'intérieur : neuf familles
d'invariants, toutes calculables vite, **zéro survivant** — ni en corrélation, ni en classification.

**La formulation du livre.** *Assez fin pour distinguer ⇒ trop fin pour classer ; assez grossier
pour classer ⇒ trop grossier pour prédire.*

**Statut.** `[CALCULÉ]` — la barrière est **citée** en amont, et **retrouvée** en aval.

---

# LIVRE IX — GLOSSAIRE BILINGUE

*La langue RATISS à gauche, le terme standard à droite. Ce tableau sert à parler aux autres.*

| RATISS | terme standard |
|---|---|
| point | variable booléenne |
| polarité | valeur de vérité |
| affectation | assignation |
| triangle | clause de 3 littéraux |
| couche | formule CNF 3-SAT |
| épaisseur `δ = m/n` | ratio clauses/variables |
| occurrence | degré (d'une variable) |
| point de bord | variable d'occurrence 1 |
| point pur | littéral pur |
| point figé | variable du backbone |
| gel | fraction de backbone |
| espace des solutions | ensemble `SAT` |
| grappe | composante connexe de l'espace des solutions |
| `W` | nombre de composantes |
| plus grande grappe | taille du plus grand cluster |
| diamètre | diamètre de Hamming |
| transfert | retournement de variable (*flip*) |
| course | exécution d'une recherche locale |
| réduction / demi-rotation | propagation unitaire |
| temps de relaxation | temps de convergence (recherche locale) |
| bord d'impossibilité | seuil de satisfiabilité |
| bord de viscosité | seuil de « clustering » / dynamique |
| noyau dur | fraction d'instances SAT non résolues |
| `λ₂` | connectivité algébrique |
| complexe de drapeau | complexe de cliques |
| complexe de Vietoris-Rips | idem, avec une métrique |
| `β₀, β₁, β₂` | nombres de Betti |
| `χ` | caractéristique d'Euler |
| gap de Hodge | gap spectral du laplacien combinatoire |
| entropie des barres | entropie de persistance |
| `#SAT` | comptage de solutions |
| entropie des solutions | entropie de configuration |
| `ρ` | ratio description / espace |
| régime succinct | représentation succincte |
| régime explicite | représentation étendue |
| hamiltonien local | modèle de physique statistique local |
| arbre de décision linéaire | *linear decision tree* |
| borne d'arrangement | borne de zone (arrangement d'hyperplans) |
| pont | borne « composantes ⇒ feuilles » |
| exactitude équilibrée | *balanced accuracy* |
| `p` de permutation | test de permutation |
| corrélation de rang | Spearman |
| deux thermomètres | deux protocoles de mesure |
| hors échantillon | *held-out* |
| témoin constant | *baseline* trivial |

---

# LIVRE X — EXERCICES

*Vingt exercices, tous faisables à la main. Les solutions sont données après chaque série.*

---

## Série A — Les objets (exercices 1 à 5)

**Exercice 1.** Combien d'affectations a une couche à `n = 4` points ?

**Exercice 2.** Combien de triangles distincts peut-on former sur `n = 4` points, si l'on ne se
soucie pas des polarités ?

**Exercice 3.** Écrire les quatre affectations de `n = 2` et dire lesquelles calment le triangle
`{x₁=0, x₂=1}`.

**Exercice 4.** Une couche a `n = 10` et `m = 43`. Quelle est son épaisseur ? Est-elle au-dessus ou
en dessous du bord d'impossibilité (`≈ 4,45`) ?

**Exercice 5.** Dans la couche `{x₁=1,x₂=0,x₃=1}`, `{x₁=0,x₂=0,x₃=1}`, quel point est **figé** par
la réduction ?

### Solutions

**1.** `2⁴ = 16`.

**2.** `C(4,3) = 4` triplets de points. Mais avec les polarités, chaque triplet donne `2³ = 8`
triangles possibles, donc `4 × 8 = 32` triangles distincts.

**3.** `00, 01, 10, 11`. Le triangle exige `x₁=0` ou `x₂=1`. Calment : `00` ✓ (`x₁=0`), `01` ✓
(les deux), `10` ✗, `11` ✓ (`x₂=1`). Donc `00, 01, 11` — trois sur quatre.

**4.** `δ = 43/10 = 4,3`. **En dessous** du bord `4,45` : la couche est plutôt calmable.

**5.** `x₃=1` apparaît dans les deux triangles → **figé à `1`**. `x₂=0` apparaît dans les deux →
**figé à `0`**. `x₁` prend `1` puis `0` → libre. Après réduction, il ne reste que `x₁`.

---

## Série B — Les mesures (exercices 6 à 10)

**Exercice 6.** Pour `S = {00, 11}` sur `n = 2`, donner `W`, la plus grande grappe, le gel, le
diamètre.

**Exercice 7.** Pour `S = {000, 001, 010, 011}` sur `n = 3`, donner `W` et le gel.

**Exercice 8.** Une couche a `12` solutions sur `n = 5`. Quelle est l'entropie des solutions ?

**Exercice 9.** Deux solutions diffèrent par `4` coordonnées sur `n = 6`. Sont-elles voisines ?

**Exercice 10.** Un espace a `W = 3` et `8` solutions. Quelle est la plus grande grappe possible ?
La plus petite ?

### Solutions

**6.** `00` et `11` diffèrent de `2` → non voisines → `W = 2`. Plus grande grappe `= 1/2 = 0,5`.
`x₁` vaut `0` puis `1` → libre ; `x₂` aussi → **gel `= 0`**. Diamètre `= 2`.

**7.** `000—001` voisines, `001—011` voisines, `011—010` voisines, `010—000` voisines →
**une seule grappe**, `W = 1`. `x₁` vaut `0` partout → figé ; `x₂` varie ; `x₃` varie → **gel
`= 1/3`**.

**8.** `log₂12 / 5 ≈ 3,585 / 5 ≈ 0,717`.

**9.** Non : voisines signifie distance **exactement** `1`.

**10.** Plus grande grappe possible : `6` (les deux autres grappes ont `1` point chacune). Plus
petite possible : `3` (trois grappes égales).

---

## Série C — Le pont (exercices 11 à 15)

**Exercice 11.** La fonction « `x₁` » sur `n = 2` : combien de grappes, et combien de feuilles au
minimum ?

**Exercice 12.** La fonction « `x₁` et `x₂` différents » sur `n = 3` (XOR sur les deux premiers
points) : combien de grappes ?

**Exercice 13.** « Exactement 1 point à `1` sur `n = 3` » : combien de grappes ?

**Exercice 14.** D'après le pont, combien de feuilles faut-il au minimum pour l'exercice 13 ?

**Exercice 15.** Pour `k = 4` questions en dimension `n = 3`, combien de régions au maximum ?

### Solutions

**11.** `S = {10, 11}` : voisines → `W = 1`. Une feuille suffit (le test `x₁ ≤ 0,5`).

**12.** `S = {100, 101, 110, 111}` (les points où `x₁ ≠ x₂`, avec `x₃` libre). `100—101` voisines,
`110—111` voisines, `101—111` voisines → **tout est connexe**, `W = 1`.

**13.** `S = {100, 010, 001}`. Les trois sont à distance `2` l'un de l'autre → **aucune voisine** →
`W = 3`.

**14.** `k ≥ 3`.

**15.** `Σ_{i≤3} C(4,i) = 1 + 4 + 6 + 4 = 15`.

---

## Série D — Les phénomènes et la méthode (exercices 16 à 20)

**Exercice 16.** On mesure un taux de satisfiabilité avec `100` couches. Quelle est l'erreur type ?
Avec `400` ?

**Exercice 17.** On mesure `δ_bord = 4,50` avec une erreur de `±0,05`, puis `δ_bord = 4,30` avec une
erreur de `±0,25`. Peut-on conclure que le bord a reculé ?

**Exercice 18.** Un invariant donne une exactitude équilibrée de `0,55` avec `p = 0,30`. Que
conclut-on ?

**Exercice 19.** Un invariant est constant. Que vaut son exactitude équilibrée, et pourquoi est-ce
utile ?

**Exercice 20.** Un résultat tient avec le thermomètre `T1` (corrélation `+0,4`) et donne `−0,3`
avec `T2`. Que conclut-on ?

### Solutions

**16.** `0,5/√100 = 0,05` ; `0,5/√400 = 0,025`.

**17.** **Non.** L'écart est de `0,20`, et l'erreur combinée est d'environ `0,25` : l'écart est
**dans le bruit**. C'est exactement l'erreur du cycle 34.

**18.** On ne conclut **rien** : `p = 0,30` est très loin du seuil `0,05`. Le `0,55` est du hasard.

**19.** Exactement `0,5`. C'est le **témoin** : il vérifie que la métrique est juste. Si le témoin ne
vaut pas `0,5`, c'est le **mètre** qui est faux.

**20.** On conclut que **ce n'est pas une prédiction**. Une corrélation qui change de signe avec le
thermomètre mesure le thermomètre, pas la couche.

---

# LIVRE XI — PARCOURS DE LECTURE ET INDEX

## XI.1 — Trois parcours

**Le parcours court (une heure).** Livre I, chapitres 1, 2, 3. Puis les études 1 et 2 du Livre I
(chapitre 7). Puis le Livre IV.1 (le pont) et sa portée. **C'est tout ce qu'il faut pour comprendre
ce que le programme a trouvé et ce qu'il n'a pas trouvé.**

**Le parcours méthodologique (une demi-journée).** Livre I, chapitre 8 (les cinq règles). Puis
Livre VII (les sept autres). Puis Livre V.14 (les huit fautes). **C'est le parcours utile si tu
veux faire de la recherche : c'est la partie qui t'évitera de te mentir.**

**Le parcours complet (une semaine).** Tout, dans l'ordre. Les exercices du Livre X à la fin de
chaque livre.

## XI.2 — Les cinq choses à retenir

1. **La langue est petite** : neuf chapitres, quarante-six entrées. Tout le reste est vérification.
2. **La difficulté a deux bords** : l'impossibilité et la viscosité. Elle vit au second.
3. **Le pont est faux** : `W ≤ 2^k` tombe à `n = 7` sur l'arbre qui accepte `{somme(x) = 2}`
   (`W = C(n,2)`, `k = 4`). **Aucune borne `W ≤ f(k)` ne peut tenir.** Neuf campagnes tombent
   ensemble.
4. **Aucun invariant ne prédit** : neuf familles, zéro survivant, ni en corrélation ni en
   classification.
5. **Le matériau n'a pas de grain** : `55` formes pour `57` espaces. Il n'y a presque pas d'espèces.

## XI.3 — Index général

**Chiffres**
- `δ` (épaisseur) — 1.5
- `W` (grappes) — 3.2, III.21
- `β₀, β₁, β₂` — III.9
- `χ` — III.10
- `λ₂` — 3.7, III.11
- `ρ` — III.16
- `p` (permutation) — III.19

**A**
- affectation — 1.2
- arrangement — II.11, IV.3
- arbre de décision linéaire — II.12, IV.1

**B**
- backbone — 3.5, II.17
- bord d'impossibilité — 4.1
- bord de viscosité — 4.2
- borne d'arrangement — IV.3

**C**
- calme — 2.4
- caractéristique d'Euler — III.10
- circuit booléen — II.13
- classification — V.11
- compression — III.16, VIII.7
- contractilité — IV.5
- corrélation de rang — III.20
- couche — 1.4
- course — 2.2
- criticité — 4.3, VIII.8
- cube — II.1

**D**
- demi-espace — II.20, IV.2
- demi-rotation — 2.3
- description succincte — II.14
- diamètre — 3.4
- distance de Hamming — II.2
- deux bords — 4.5, IV.10
- deux thermomètres — 8.1

**E**
- épaisseur — 1.5
- espace des solutions — 3.1
- écartement — 3.8
- entropie des barres — III.12
- entropie des solutions — III.14
- exactitude équilibrée — III.18
- exercices — Livre X

**F**
- fautes d'instrument — V.14
- franchissement — IV.1

**G**
- gel — 3.5
- glossaire bilingue — Livre IX
- grappe — 3.2
- grille — II.10, IV.7

**H**
- hamiltonien local — II.16, VIII.7
- hors échantillon — 8.2

**I**
- impossible — 2.4
- invariance par permutation — VII.2

**J**
- jamming — VIII.3

**L**
- laplacien de Hodge — III.11
- littéral — II.4

**N**
- nombres de Betti — III.9
- noyau dur — III.15
- Nash (impair de) — IV.13, VIII.5

**O**
- occurrence — 1.6

**P**
- parité — 5.4, III.17
- percolation — VIII.2
- plus grande grappe — 3.3
- point — 1.1
- point de bord — II.18
- point figé — II.17
- point pur — II.19
- polarité — 1.2
- pont — 5.1, IV.1
- preuves naturelles — VIII.10
- protéines — VIII.4
- `PPA`/`PPAD` — VIII.6

**R**
- réduction — 2.3
- registre des réfutations — Livre V
- relaxation (temps) — 3.6
- rivage — 4.1

**S**
- sortie A / sortie B — Livre XI.1
- succinct — II.14

**T**
- table de vérité — II.15
- témoin constant — 8.4, VII.3
- transfert — 2.1
- triangle — 1.3

**V**
- verres de spin — VIII.1
- Vietoris-Rips — II.9
- viscosité — 4.2

## XI.4 — Colophon

**Ce livre** contient deux dictionnaires : le petit (Livre I) et le grand (Livres II à XI). Il est
écrit à partir de **vingt-neuf campagnes** de calcul, **quarante-trois mille contrôles**, neuf
réfutations, deux rétractations, et **un seul résultat physique confirmé deux fois** : les deux
bords.

**La règle du livre, une dernière fois :**

> *Aucune phrase sans étiquette. Aucune mesure sans erreur type. Aucun résultat sans deux
> thermomètres. Aucun critère choisi après les données sans test hors échantillon.*

**Et la phrase qui résume le tout :**

> **Un livre qui ne se rétracte jamais ne vaut rien. Celui-ci s'est rétracté deux fois, et il
> continue.**

---

# LIVRE XII — REGISTRE DES CAMPAGNES

*Les vingt-neuf campagnes, dans l'ordre. Pour chacune : ce qu'elle demandait, ce qu'elle a trouvé,
ce qu'elle a tué. C'est la mémoire du livre.*

| # | la question | le résultat | le statut |
|---|---|---|---|
| 07 | les composantes de l'espace des solutions | outillage `β` sur `F₂` | `[CALCULÉ]` |
| 07b | persistance des drapeaux | outillage | `[CALCULÉ]` |
| 08 | la rotation sur les triplets | outillage | `[CALCULÉ]` |
| 09 | les couches d'hyper-triangles | outillage | `[CALCULÉ]` |
| 09b | le pgcd et les transferts | outillage | `[CALCULÉ]` |
| 09c | la demi-rotation | outillage | `[CALCULÉ]` |
| 10 | le comptage des cellules | outillage | `[CALCULÉ]` |
| 11 | la borne de Ben-Or | première version | `[CALCULÉ]` |
| 12 | la persistance sur les formules | outillage | `[CALCULÉ]` |
| 13 | **le pont** invariant → borne | `W ≤ 2^k`, `990/990` | `[DÉMONTRÉ]` |
| 14 | la vision rotationnelle | transferts, pgcd, demi-rotation ; `1 253/1 253` | `[CALCULÉ]` |
| 15 | cinq définitions de « couche » | comparées sur les triplets | `[CALCULÉ]` |
| 16 | les trois régimes du pont | **linéaire** en dim 1 ; `242/242` | `[CALCULÉ]` |
| 17 | le pont est-il serré ? | la grille l'atteint | `[CALCULÉ]` |
| 18 | le facteur et le degré | `n/(n!)^{1/n} → e` | `[CALCULÉ]` |
| 19 | le nombre de sous-fonctions | mesure non canonique | **`[ABANDON]`** |
| 20 | le décodeur V9 | tué par le comptage ; `771/771` | `[DÉMONTRÉ]` |
| 21 | les quatre lois portfolio | `256` formules ; loi 1 sans collision | `[CALCULÉ]` |
| 22 | la loi 1 sur une vraie population | `4` signatures, `3` collisions | **`[RÉFUTÉ]`** |
| 23 | la parité | coût = taille de l'espace ; `130/130` | `[CALCULÉ]` |
| 24 | le registre de compression | `SAT` est **explicite** ; `210/210` | `[CALCULÉ]` |
| 25 | SAT comme phénomène | le pic existe, mais pas à `4,267` | `[ÉCHEC DOCUMENTÉ]` |
| 26 | le transfert comme thermomètre | **les deux bords** ; `21/27` | `[CALCULÉ]` |
| 27 | le backbone prédit-il ? | `+0,12` à `+0,38` ; `870/870` | `[FRAGILE]` |
| 28 | lire le gel sans énumérer | `16` solutions suffisent ; `696/696` | `[FRAGILE]` |
| 29 | le thermomètre en grand | corrélations négatives ; `712/712` | **`[RÉFUTÉ]`** |
| 30 | le tamis à deux thermomètres | six invariants locaux, **zéro survivant** | **`[RÉFUTÉ]`** |
| 31 | les invariants non locaux | grappes survivent `8/15` puis `9/15` | `[FRAGILE]` |
| 32 | deux prédictions écrites d'avance | `6/15`, `4/14`, `2/8`, `2/10` | **`[RÉFUTÉ]`** |
| 33 | classer, pas corréler | `p ≥ 0,184` | **`[RÉFUTÉ]`** |
| 34 | l'exposant du rivage | recul `0,54`, exposant non identifiable | **`[RÉTRACTÉ]`** |
| 35 | le bord jusqu'à `n = 40` | écart `0,25` sur le même bord | **`[RÉTRACTÉ]`** |
| 36 | le pont est-il vrai ? | `17 686` vérifications, trou identifié | `[CONJECTURE]` |
| 37 | le catalogue des formes | `55` formes pour `57` espaces | `[CALCULÉ]` |
| 38 | le pont fort est-il vrai ? | **contre-exemple** `W=9, k=4` | **`[RÉFUTÉ]`** |
| 39 | la loi 2 sur une vraie population | collision mixte partout ; `λ₂` aveugle | **`[RÉFUTÉ]`** |
| 40 | le grain, élargi | `491` objets, `7` espèces, toutes à `δ=2,0` | `[CALCULÉ]` |
| 41 | quelle est la vraie borne de `W` ? | `W = C(n,2)` avec `k=4` — **le pont est faux** | **`[RÉFUTÉ]`** |

---

## XII.1 — Ce que le registre montre

**Trois phases.**

1. **L'outillage** (07 à 12) : construire les mesures. Rien ne tombe, rien ne prouve.
2. **Le pont** (13 à 18) : six campagnes, six résultats qui **tiennent**. C'est la seule phase où le
   programme a **accumulé**.
3. **La chasse aux invariants** (19 à 33) : quinze campagnes, **neuf réfutations**, deux
   rétrogradations, deux rétractations. C'est la phase où le programme a **détruit**.

**Et deux campagnes de sortie** (36, 37) après l'arrêt des cycles de mesure.

## XII.2 — Le compte honnête

| catégorie | nombre |
|---|---|
| résultats qui tiennent (`[DÉMONTRÉ]` ou `[CALCULÉ]`) | **9** |
| conjectures soutenues | **3** |
| réfutations | **9** |
| rétractations | **2** |
| abandons | **1** |
| échecs documentés | **1** |

> **Neuf qui tiennent, neuf qui tombent.** Ce n'est pas un échec : c'est un **taux de survie** — et
> c'est la seule chose qui distingue un programme de recherche d'une collection d'affirmations.

---

# LIVRE XIII — CE QUI RESTE OUVERT

*Cinq questions, et pour chacune : pourquoi elle est ouverte, et ce qu'il faudrait.*

---

## XIII.1 — Le franchissement

**La question.** Une grappe peut-elle traverser l'hyperplan de la racine sans que le recollement
« gauche + droite » ne compte deux fois ?

**FERMÉE au cycle 41 — et la réponse est que la feuille déconnectée FAIT déborder `W`.**

L'arbre de profondeur `2` qui accepte `{somme(x) = 2}` a `k = 4` feuilles et `W = C(n,2)`
composantes isolées. À `n = 7`, `W = 21 > 16 = 2^k`.

> **Théorème.** Pour tout `k ≥ 4` et tout `N`, il existe `n` et un arbre à `k` feuilles dont
> l'ensemble accepté a au moins `N` composantes. **Aucune borne `W ≤ f(k)` ne peut tenir.**

**Le pont est mort**, et la question de XIII.1 avec lui.

---

## XIII.2 — La loi 2

**La question.** Le gap de Hodge (III.11) sépare-t-il la satisfiabilité ?

**Pourquoi elle est ouverte.** C'est la **seule** des quatre lois des travaux V9 qui n'a jamais été
testée sur une vraie population. Elle a été mesurée à `7` valeurs sur `256` formules — population
dégénérée.

**Ce qu'il faudrait.** Le protocole du cycle 22 : `2 000` couches, `n = 4`, `641` / `1359`, et le
test de permutation du cycle 33.

---

## XIII.3 — L'exposant du bord

**La question.** `δ_imp(n)` suit-il une loi de puissance, et avec quel exposant ?

**Pourquoi elle est ouverte.** L'instrument est trop petit : sept points, `n ≤ 20`, `±0,25`
d'erreur (IV.11).

**Ce qu'il faudrait.** `n ≥ 40`, `≥ 10` valeurs, `≥ 400` couches par point. **Le coût est chiffré :
environ `40 ×` le cycle 35.**

---

## XIII.4 — Le grain

**La question.** Existe-t-il **une** famille de couches où les espaces de solutions ont des
**espèces** ?

**Pourquoi elle est ouverte.** Le catalogue (IV.12) a trouvé `55` formes pour `57` espaces — mais
sur `n = 10..14`, `δ = 3,0 ; 3,5` seulement. **Peut-être que le grain apparaît ailleurs** : à
d'autres épaisseurs, à d'autres tailles, ou avec d'autres traits.

**Ce qu'il faudrait.** Élargir le catalogue : plus de tailles, plus d'épaisseurs, et des traits
**plus grossiers** — en sachant que les traits grossiers ne prédisent rien (V.8).

**FERMÉE au cycle 40.** Catalogue élargi : `n = 8..16`, `δ = 2,0 .. 3,5`, `491` objets →
**`449` formes → `7` espèces**. Et **toutes les espèces sont à `δ = 2,0`**, le régime **mou**.

> **Le grain n'est pas une propriété du matériau : c'est une propriété de la facilité. Quand la
> couche est molle, toutes se ressemblent ; quand elle devient dure, chacune devient unique.**

La conclusion principale est donc **confirmée**, pas renversée.

---

## XIII.5 — La réduction prouvée

**La question.** Existe-t-il un encodage **comprimé** de `3-SAT` (par exemple en hamiltonien local)
dont la réduction soit **prouvée** ?

**Pourquoi elle est ouverte.** Le registre de compression (IV.8) montre que `3-SAT` est
**explicite** (`ρ = 72`) et qu'un hamiltonien local est **comprimé** (`ρ = 8`). **Faire passer
`SAT` dans le régime comprimé est structurellement la bonne direction** — c'est ce que la démarche
t-J visait.

**Ce qu'il faudrait.** Une application calculable en temps polynomial de `3-SAT` vers un hamiltonien
local, **et** une preuve que la satisfiabilité équivaut à une propriété de l'état fondamental. **La
seconde moitié est le vrai travail.**

**Le test de refus, et il est simple.** *Si l'encodage contient une recherche, ce n'est pas une
réduction.* C'est exactement ce qui disqualifie le code de V9 : il fait une recherche exhaustive,
puis ajoute une pénalité qui dépend du résultat.

---

## XIII.6 — La phrase de la fin

> **Ce livre ne résout pas `P vs NP`. Il dit exactement ce qui tient, ce qui est tombé, ce qui reste
> ouvert, et ce qu'il faudrait pour chaque question. C'est ce qu'un livre de mathématiques doit
> faire — et c'est déjà beaucoup.**
