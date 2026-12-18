# CATALOGUE DES FORMES — et pourquoi il n'y a presque pas d'espèces

**RATISS Labs · cycle 37 (sortie B) · 16 décembre 2026**

---

## 1. Le projet : décrire, sans prédire

La sortie A a montré que le pont ne touche pas les circuits. La sortie B change d'objet : **décrire
la structure de l'espace des solutions pour elle-même**, sans aucun objectif de prédiction.

Signature d'un espace de solutions (5 nombres, tous exacts) :

| trait | ce qu'il mesure |
|---|---|
| `grappes` | nombre de bassins (composantes du graphe des solutions) |
| `plus grande` | fraction de l'espace dans le plus gros bassin |
| `gel` | fraction des points figés (backbone) |
| `diamètre` | distance de Hamming maximale entre deux solutions |
| `taille` | `log₂` du nombre de solutions |

## 2. Le résultat : `55` formes pour `57` espaces

```text
57 espaces de solutions décrits ; 55 formes distinctes
```

**Deux collisions seulement.** Autrement dit : **chaque espace de solutions est presque sa propre
espèce.**

Et le détail confirme qu'il n'y a pas d'archétype :

- `grappes` va de `1` à `8` ;
- `plus grande` va de `0,26` à `1,00` ;
- `gel` va de `0,00` à `0,92` ;
- `taille` va de `1` à `6` (de `2` à `64` solutions).

Aucun trait n'est concentré : **tout le cube des signatures est occupé**.

## 3. Ce que ça explique — et c'est le vrai apport de B

Pourquoi huit familles d'invariants ont-elles échoué (cycles 30 à 33) ? La botanique donne la
réponse **descriptive** :

> **Il n'y a pas de forme récurrente sur laquelle se caler.**

Un invariant qui prédit doit s'appuyer sur une **régularité** : « les espaces de telle forme sont
durs ». Si presque chaque espace est une forme à part, il n'y a **rien à quoi accrocher** la
prédiction. Ce n'est pas que les invariants étaient mal choisis : c'est que **le matériau n'a pas
de grain**.

C'est la même conclusion que le cycle 26 par un autre chemin : la difficulté est une **position**
dans une famille, pas une propriété d'une couche — et ici, la famille elle-même est
**idiosyncrasique**.

## 4. Ce que le catalogue est, et n'est pas

**C'est** une description exacte, reproductible, de 57 objets — avec leurs 5 traits, vérifiés
invariants par permutation (`228/228` contrôles).

**Ce n'est pas** une taxonomie utile : `55` formes pour `57` objets, c'est une liste, pas une
classification. Une vraie taxonomie demanderait des traits **plus grossiers** — et le cycle 30 a
montré que les traits grossiers ne prédisent rien.

**Il y a donc une tension structurelle, et elle est le résultat :** *assez fin pour distinguer ⇒
trop fin pour classer ; assez grossier pour classer ⇒ trop grossier pour prédire.*

## 5. La phrase

> **Les espaces de solutions n'ont pas d'espèces : ils ont des individus. C'est pour ça qu'aucun
> invariant n'a mordu — il n'y avait pas de grain à mordre.**

## 6. Ce que ça laisse au programme

| objet | statut |
|---|---|
| le pont fort `W ≤ k` | `[CONJECTURE]` — 17 686 vérifications |
| le lemme de connexité des demi-espaces | `[CONJECTURE FORTE]` |
| la portée du pont (modèle, pas borne) | `[DÉMONSTRATION]` |
| le catalogue (57 objets, 5 traits) | `[CALCUL]` |
| l'absence d'espèces | `[CALCUL]` — 55 formes / 57 objets |

**Et la seule question qui reste, après A et B :** *si les espaces n'ont pas d'espèces, alors
toute théorie de la difficulté doit être une théorie de l'individu — et une théorie de l'individu
n'est plus une théorie, c'est une résolution.*

C'est peut-être la réponse la plus honnête que ce programme puisse donner à `P vs NP` : **non pas
« c'est dur », mais « il n'y a pas de grain »**.
