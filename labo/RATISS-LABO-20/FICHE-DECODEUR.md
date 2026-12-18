# FICHE — Pourquoi un « décodeur topologique » ne peut pas marcher (par comptage)

**RATISS Labs · cycle 20 · 16 décembre 2026**
Statuts : `[CALCUL]` pour les 256 instances, `[DÉMONSTRATION]` pour le lemme de comptage.

---

## 1. La logique testée (celle de RATISS V9)

> Attacher un complexe à une instance de 3-SAT, calculer un invariant topologique, et lire
> dans cet invariant si l'instance est satisfiable.

C'est une logique légitime, et c'est la seule chose à garder de V9 : le code du dépôt force
`β₁ = 2` dès quatre sommets, ce que la carte des travaux signale déjà.

## 2. Le test, exact et complet

`n = 3` variables, les `8` clauses possibles, donc les **256** formules. Satisfiabilité
calculée exactement. Deux complexes canoniques : le graphe des **littéraux** (6 sommets,
arête si cooccurrence dans une clause) et le graphe des **variables** (3 sommets). Moteur du
cycle 07, **aucune valeur forcée**. Bilan : **771/771 contrôles**.

| invariant | valeurs distinctes sur 256 formules | collisions mixtes SAT / non-SAT |
|---|---|---|
| signature de Betti `(β₀,β₁,β₂)` | **7** | **1** |
| code-barres complet | **24** | **1** |

La collision explicite, en Betti : `((1,0,1),(1,0,0))` porte à la fois une formule
satisfiable et la formule insatisfiable (les 8 clauses). **Le décodeur ne peut donc pas
fonctionner**, même avec le code-barres complet.

## 3. Ce n'est pas un accident d'implémentation — c'est du comptage

**Lemme.** Soit `I` un invariant prenant au plus `V` valeurs sur une famille de `N` instances.
Si `I` sépare les instances, alors `V ≥ N`.

*Preuve.* Une application de `N` instances vers `V` valeurs est injective sur les classes
utiles ; deux instances de même valeur sont indistinguables. ∎

Ici `N = 256 = 2⁸` et `V = 7` ou `24`. Pour `n` variables, le nombre de formules est
`2^Θ(n³)` : **tout invariant qui décode doit prendre une valeur par instance**, donc être
exponentiellement riche. Un invariant « petit » est mort **par comptage**, avant toute
question de calculabilité.

## 4. Ce qui survit, et ce que ça coûte

Le **code-barres** est un invariant *complet* de la filtration : il est assez riche. Mais
c'est précisément parce qu'il est aussi gros que l'instance. **On ne compresse pas une
instance en un nombre sans perdre l'information qui la distingue des autres.**

C'est la version combinatoire de ce que le cycle 18 a mesuré en géométrie : le pont s'effondre
quand la dimension croît ; ici, le décodeur s'effondre parce que l'invariant est trop petit.
**Deux effondrements, même cause : l'information manque.**

## 5. Ce que ça change pour la suite

1. **Abandonner la piste « décoder la difficulté dans un invariant court ».** Elle est tuée
   par le comptage, pas par une barrière sophistiquée.
2. **Ce qui reste ouvert** : les invariants **exponentiellement riches** (le code-barres
   entier, la table de vérité) — mais alors il n'y a plus de gain.
3. **La seule direction non tuée par le comptage** est celle du cycle 16 : borner une
   **ressource** par un invariant sur un **modèle restreint**. Là, l'invariant n'a pas besoin
   de séparer les instances : il doit seulement être **grand** quand la ressource est grande.
   C'est une exigence beaucoup plus faible, et c'est pour cela que Ben-Or tient depuis 1983.

## 6. Ce que cette fiche ne dit pas

Elle ne dit pas que la topologie est inutile pour `P vs NP`. Elle dit qu'un invariant **court**
ne peut pas encoder une instance **longue**. Les ponts qui marchent (Ben-Or, la parité, les
bornes monotones) ne cherchent pas à *reconnaître* l'instance : ils majorent une ressource.
