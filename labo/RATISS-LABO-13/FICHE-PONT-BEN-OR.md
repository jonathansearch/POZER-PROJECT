# FICHE — Le pont `invariant → borne inférieure`, premier étage : Ben-Or

**RATISS Labs · cycle 13 · 16 décembre 2026**
Statuts : `[DÉMONSTRATION]` pour la preuve, `[CALCUL]` pour les tables, `[SOURCE]` pour
Ben-Or 1983.

---

## 1. Le problème que ce pont résout

Une formalisation nouvelle ne vaut rien seule. Elle vaut si elle produit une phrase de cette
forme :

> **« Cet invariant est grand, donc aucun algorithme de ce modèle ne peut être court. »**

C'est ce qu'on appelle un **pont** : un nombre qu'on sait calculer minore une ressource de
calcul. Sans pont, un langage décrit ; avec un pont, il démontre.

Le pont le plus simple qui existe est dû à Ben-Or, et il tient en cinq lignes.

## 2. Énoncé `[DÉMONSTRATION]`

Soit `S ⊆ ℝⁿ` et `W(S)` le **nombre de composantes connexes** de `S`. Soit `T` un arbre de
décision **linéaire** décidant l'appartenance à `S` (chaque test est le signe d'une fonction
affine), de profondeur `k`. Alors

```text
k ≥ log₂ W(S)
```

**Preuve.**

1. Une feuille de `T` est l'intersection de `k` demi-espaces ouverts : elle est **convexe**,
   donc connexe.
2. Les feuilles sont deux à deux disjointes et recouvrent `ℝⁿ`.
3. Soit `C` une composante connexe de `S`. Comme `C` est recouvert par les feuilles et que
   celles-ci sont disjointes, `C` est réunion des `C ∩ feuille` ; ces morceaux sont ouverts
   dans `C` et disjoints. Par connexité de `C`, un seul est non vide.
4. Donc chaque composante occupe une feuille distincte : `W(S) ≤` nombre de feuilles
   `≤ 2^k`. ∎

**Conséquence.** Un nombre entier — donc calculable exactement — minore une ressource de
calcul. Le cas des arbres algébriques de degré `d` est le théorème complet de Ben-Or :
`k = Ω(log W)` `[SOURCE]`. Nous n'utilisons ici que le cas linéaire, parce qu'il est
démontrable sans recours externe.

## 3. Ce que le langage RATISS calcule exactement

`W(S)` n'est pas toujours calculable. Il l'est dans deux situations, et ce sont elles que
le cycle 13 exploite.

### 3.1 `S = {x : p(x) = 0}` : `W` = nombre de racines réelles distinctes

Calculé sans flottant par la **suite de Sturm** sur `ℚ` : divisions euclidiennes exactes,
puis `W = V(−∞) − V(+∞)` (variations de signe). Validé sur **889 contrôles** :

| lot | contenu | contrôles |
|---|---|---|
| A1 | 210 multensembles de 4 racines dans `{−3,…,3}` | 210 |
| A2 | 648 trinômes, comparés au moteur du cycle 03 | 648 |
| A3 | `(x²+1)^k`, `k=1..5` : `W=0` | 5 |
| A4 | `(x−1)^k`, `k=1..6` : `W=1` | 6 |
| A5 | 20 trinômes comparés au texte du cycle 03 | 20 |

### 3.2 `S` défini par des inégalités strictes : `W` par témoins exacts

On **exhibe** un point exact par composante candidate : cela prouve `W ≥ N` sans aucun
calcul numérique. La majoration `W ≤ N` est la preuve, pas le programme — c'est dit
franchement.

| famille | ensemble | `W` | témoins |
|---|---|---|---|
| motifs de signes | `∏ xᵢ ≠ 0` | `2ⁿ` | `xᵢ = ±1` |
| ordres | tous les `xᵢ` distincts | `n!` | permutations de `(1,…,n)` |
| combiné | distincts et non nuls | `n!·2ⁿ` | produit des deux |

## 4. La table de dureté `[CALCUL]`

`⌈log₂ W⌉` est la borne **certifiée** ; les deux dernières colonnes sont deux algorithmes
corrects, qui doivent coûter au moins la borne — c'est le contrôle de cohérence du pont.

| n | n! | ⌈log₂ n!⌉ | insertion | fusion | n!·2ⁿ | ⌈log₂(n!·2ⁿ)⌉ |
|---|---|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 0 | 2 | 1 |
| 2 | 2 | 1 | 1 | 1 | 8 | 3 |
| 3 | 6 | 3 | 3 | 4 | 48 | 6 |
| 4 | 24 | 5 | 6 | 5 | 384 | 9 |
| 5 | 120 | 7 | 10 | 11 | 3 840 | 12 |
| 6 | 720 | 10 | 15 | 13 | 46 080 | 16 |
| 7 | 5 040 | 13 | 21 | 15 | 645 120 | 20 |
| 8 | 40 320 | 16 | 28 | 17 | 10 321 920 | 24 |
| 9 | 362 880 | 19 | 36 | 28 | 185 794 560 | 28 |
| 10 | 3 628 800 | 22 | 45 | 31 | 3 715 891 200 | 32 |
| 11 | 39 916 800 | 26 | 55 | 34 | 81 749 606 400 | 37 |
| 12 | 479 001 600 | 29 | 66 | 37 | 1 961 990 553 600 | 41 |
| 13 | 6 227 020 800 | 33 | 78 | 40 | 51 011 754 393 600 | 46 |
| 14 | 87 178 291 200 | 37 | 91 | 43 | 1 428 329 123 020 800 | 51 |
| 15 | 1 307 674 368 000 | 41 | 105 | 46 | 42 849 873 690 624 000 | 56 |
| 16 | 20 922 789 888 000 | 45 | 120 | 49 | 1 371 195 958 099 968 000 | 61 |

Lecture : la borne est **exponentielle quand `W` l'est**. Le pont ne « crée » pas la dureté ;
il la **lit** dans un invariant. C'est exactement le rôle que tu cherchais.

## 5. Ce qui manque pour aller jusqu'aux circuits — le vrai mur

Le pont ci-dessus porte sur un modèle très faible (arbres de décision linéaires). Pour
toucher P vs NP il faudrait la même phrase avec, à droite, la **taille d'un circuit
booléen**. Trois pièces manquent, et il faut les nommer précisément :

1. **Un ensemble canonique attaché à une fonction.** Un circuit calcule une fonction
   `f : {0,1}ⁿ → {0,1}` ; il faut lui associer un complexe `K(f)` *sans choix arbitraire*.
   C'est le programme GCT (Mulmuley–Sohoni) qui tente exactement cela, avec la géométrie
   algébrique et la théorie des représentations.
2. **Un invariant qui minore la taille.** Il faut un théorème `taille(f) ≥ g(invariant)`.
   Personne n'en a pour les circuits généraux.
3. **Le franchissement des barrières.** Razborov–Rudich : un invariant « facile à calculer
   et grand sur presque tout » **ne peut pas** donner une borne inférieure générale. Donc
   l'invariant doit être *difficile à calculer* ou *non générique* — et c'est précisément
   là que GCT est bloqué (les « obstructions d'occurrence » ne suffisent pas).

**La leçon stratégique, et elle est utilisable tout de suite :** les résultats de borne
inférieure qui tiennent changent le **modèle** (arbres de décision, profondeur, monotonie,
communication, requêtes), pas la **notation** du modèle général. Une nouvelle écriture de
P vs NP sans changement de modèle est condamnée d'avance ; un modèle restreint bien choisi
est une porte ouverte.

## 6. Ce que RATISS apporte, très concrètement

| apport | pourquoi ça compte |
|---|---|
| calcul **exact** de `W` (Sturm, témoins rationnels) | pas d'erreur d'arrondi dans une borne inférieure |
| la borne est un **entier** `⌈log₂ W⌉` | vérifiable, pas estimable |
| le contrôle de cohérence borne ≤ coût d'un algorithme | si `W` est faux, l'inégalité casse |
| la discipline (protocole gelé, empreintes, échecs gardés) | une borne qu'on peut auditer |

Le pont est aussi un **type** pour le langage : `Pont[Invariant, Ressource]`. Un pont sans
preuve est refusé ; c'est la règle `E06` appliquée à la recherche elle-même.

## 7. Prochains étages, dans l'ordre du réalisable

1. **Arbres algébriques** (Ben-Or complet) : `k = Ω(log W)` pour un degré fixé. Il faut
   borner le nombre de composantes d'une feuille algébrique — c'est de la géométrie
   semi-algébrique réelle, faisable avec des outils exacts.
2. **Parité et TFNP/PPA** : ces classes sont définies par des arguments de parité. Le moteur
   `F₂` du cycle 07 calcule exactement ces invariants. C'est la porte la plus proche de
   « topologie → dureté ».
3. **Impossibilité distribuée** : une tâche est impossible si son complexe a une obstruction.
   Ici la topologie **prouve** déjà des impossibilités ; le pont y est standard.
4. **Circuits** : le mur. À n'attaquer qu'avec une réponse écrite aux trois barrières.
