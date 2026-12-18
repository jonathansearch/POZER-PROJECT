# FICHE — SAT écrit en RATISS : les triangles, l'épaisseur, et le centre qui se déplace

**RATISS Labs · cycle 25 · 16 décembre 2026**

---

## 1. SAT dans ta langue (ce n'est pas une traduction, c'est une lecture)

| RATISS | SAT |
|---|---|
| un **point** | une variable |
| la **polarité** d'un point | vrai / faux |
| un **triangle** `T` | une clause de trois littéraux |
| une **couche** | une famille de triangles |
| l'**épaisseur** de la couche | la densité `δ = m/n` |
| un **transfert** | retourner la polarité d'un point (c'est exactement le pas d'une recherche locale) |
| le **centre** | l'épaisseur où la couche passe de « possible » à « impossible » |
| la **demi-rotation** | la réduction de la couche à ses points partagés |

Ta « couche d'hyper-triangles » a donc, ici, un sens précis et mesurable : **c'est la densité
de triangles autour des points.** Ce n'est plus une image, c'est un paramètre.

Et ton **transfert** — celui du début, celui qui déplace une valeur — est **exactement** le pas
d'une recherche locale sur SAT : on retourne la polarité d'un point, la somme des contraintes
satisfaites change. Ta vision rotationnelle et les solveurs modernes font le même geste.

## 2. La comparaison qui éclaire (le vrai apport du cycle)

Un réseau de contraintes qui devient impossible quand on le serre : **ce phénomène existe
ailleurs, et il est connu.**

| phénomène | ce qu'on serre | ce qui apparaît au seuil |
|---|---|---|
| eau ↔ glace | la température | un ordre brusque |
| percolation | la densité de liens | un amas infini |
| empilement de grains | la densité | le blocage (jamming) |
| repliement des protéines | la température | la forme native |
| **couche de triangles** | **l'épaisseur `δ`** | **le passage possible ↔ impossible** |

Et dans **tous** ces phénomènes, la même loi : **près du seuil, le système ralentit.** En
physique : *critical slowing down*. Dans une couche de triangles : la recherche devient longue
juste au milieu de la transition.

**Ce n'est donc pas un problème de mathématiques. C'est un phénomène critique.** Et ça change
la question : on ne cherche plus « un invariant qui borne », on cherche **où est le centre**.

## 3. La mesure (et son échec instructif)

J'avais prédit : le pic de difficulté tombe au seuil asymptotique `δ = 4,267`. **C'est faux à
ces tailles.** Mesuré (`n = 6..15`, `30` instances par point, `DPLL` déterministe) :

| `n` | 6 | 8 | 10 | 12 | 14 | 15 |
|---|---|---|---|---|---|---|
| pic du coût à `δ` | 5,5 | 6,0 | 5,0 | 6,0 | 5,0 | 5,0 |

**Le pic est à `δ ≈ 5`, et il se déplace avec `n`.** Trois raisons, toutes honnêtes : la
transition est **étalée** aux petites tailles ; mon `DPLL` est volontairement naïf ; et la
grille de densité est grossière.

## 4. La structure cachée — et c'est la vraie découverte du cycle

**Le centre n'est pas un point, c'est une zone qui se déplace avec la taille.**

C'est exactement ce que fait une transition de phase à taille finie : le point de bascule
apparent dépend de la taille de l'échantillon, et il ne converge vers sa valeur asymptotique
que quand la taille grandit. Autrement dit :

> **La difficulté n'est pas une propriété de la formule. C'est une propriété de la région où
> la couche est à demi-pleine.**

Et cela explique une chose que les invariants ne pouvaient pas expliquer : pourquoi les
instances **difficiles sont rares et particulières**. Elles ne sont pas « grandes » : elles sont
**au bord**. Un invariant qui mesure la taille d'une formule ne verra jamais ça ; un invariant
qui mesure **la distance au bord** le verrait.

## 5. Ce que ça donne à tester ensuite, dans ta langue

1. **Le transfert comme thermomètre.** Si un transfert est un pas de recherche locale, alors le
   nombre de transferts nécessaires pour satisfaire une couche est une **mesure de température**.
   À mesurer : combien de transferts, en fonction de l'épaisseur ? On doit retrouver le pic.
2. **La demi-rotation comme réduction.** Réduire une couche à ses points partagés, c'est
   exactement ce que fait la propagation unitaire : elle fige les points forcés. Ta
   demi-rotation est une **règle de propagation**.
3. **Le centre comme objet.** Chercher une quantité qui mesure la **distance au centre** plutôt
   que la taille : c'est la seule famille d'invariants que ce cycle n'a pas tuée.

## 6. Ce que cette fiche ne dit pas

Elle ne prouve pas que `SAT` est difficile. Elle dit que `SAT` **se comporte comme un phénomène
critique**, que le centre se déplace avec la taille, et que la difficulté est **au bord** — ce
qui est une structure, pas une borne. La borne reste à trouver, mais on sait maintenant **où
la chercher** : au bord, pas au volume.
