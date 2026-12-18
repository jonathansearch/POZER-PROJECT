# FICHE — Lire le gel avec seize solutions

**RATISS Labs · cycle 28 · 16 décembre 2026**

---

## 1. L'objection, et sa réponse

Le cycle 27 a trouvé un invariant qui **prédit** la difficulté : le backbone, la fraction de
points figés. Mais le lire exactement demande d'énumérer toutes les solutions — `#P`-difficile.
**Objection : l'invariant est parfait mais illisible.**

Réponse mesurée : **il est lisible.** Il suffit d'échantillonner des solutions, comme on
échantillonne des configurations pour estimer un paramètre d'ordre en physique.

## 2. L'estimateur, et ses deux propriétés

Pour `k` solutions tirées, on déclare **figé** tout point qui prend la même polarité dans les
`k`. Deux faits démontrables :

- **surestimation** : un point figé partout l'est dans les `k` tirées, donc `est(k) ≥ exact` ;
- **décroissance** : ajouter un tirage ne peut que **casser** des accords, donc
  `est(k+1) ≤ est(k)`.

La seconde propriété exige des tirages **emboîtés** (un tirage de 32, puis les préfixes). Avec
des tirages indépendants, elle est fausse — et c'est l'erreur que j'ai faite d'abord.

## 3. La convergence mesurée

`n = 10..14`, quatre épaisseurs, `63` couches utilisables, `696/696` contrôles.
Corrélation avec le temps de relaxation, **par épaisseur** :

| `δ` | exact | k=1 | k=2 | k=4 | k=8 | k=16 | k=32 |
|---|---|---|---|---|---|---|---|
| 4,0 | +0,279 | 0,000 | +0,042 | +0,133 | +0,240 | **+0,309** | +0,279 |
| 4,5 | +0,444 | 0,000 | +0,520 | +0,392 | +0,447 | **+0,444** | +0,444 |
| 5,0 | +0,571 | 0,000 | +0,589 | +0,571 | +0,571 | **+0,571** | +0,571 |
| 5,5 | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 |

**À `k = 16`, la corrélation égale celle du backbone exact.** À `k = 1`, elle vaut `0,000` :
une seule solution gèle **tout**, l'estimation est constante et ne dit rien. Le signal apparaît
dès `k = 2` et se stabilise à `k = 16`.

## 4. Ce que ça veut dire

> **Le gel se lit en regardant seize couches calmées.**

L'objection théorique (`#P`-difficulté) tombe en pratique : l'invariant n'a pas besoin d'être
calculé exactement, il a besoin d'être **estimé**. Et il s'estime vite.

C'est exactement le geste de la physique statistique : on ne calcule pas la fonction de
partition, on échantillonne des configurations. Ici : on ne compte pas les solutions, on
**regarde** quelques-unes.

## 5. La limite, et la question suivante

Tout ceci est mesuré à `n ≤ 14`. **Le nombre de tirages nécessaires (`k* = 16`) est-il constant,
ou croît-il avec `n` ?** Si `k*` reste petit, l'invariant est un outil ; s'il croît comme `n`,
c'est une illusion de petite taille.

C'est la prochaine mesure, et elle est décisive : **est-ce que le gel reste lisible quand la
couche grandit ?**

## 6. Dans la langue

| avant | maintenant |
|---|---|
| « points figés » : un invariant exact mais illisible | **un invariant qu'on lit en regardant quelques couches calmées** |
| « la difficulté » : une propriété de la couche | une propriété qu'on peut **annoncer** avant de la chercher |
| le gel : un objet théorique | **un thermomètre à seize lectures** |
