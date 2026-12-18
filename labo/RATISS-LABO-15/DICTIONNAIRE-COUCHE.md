# Dictionnaire — entrée « COUCHE » (d'hyper-triangles)

**Statut global : `[OUVERT]`** — cinq définitions candidates, calculées et comparées.
Aucune n'est encore retenue : le choix appartient à Jonathan.

Le mot « couche » peut vouloir dire cinq choses différentes. Toutes sont calculables, aucune
ne dit la même chose. On les a toutes calculées sur la même famille d'exemples : les triplets
`(a,b,c)` de somme `≤ N`, pour `N = 3..12`.

---

## Couche A — seuil  `[PROPOSITION]`

**Image.** Une couche, c'est ce qui est déjà là quand le seuil monte : d'abord les petites
valeurs, puis les grandes.

**Ce que ça devient.** Une filtration : les valeurs `0,1,2,…` apparaissent une à une, et deux
valeurs sont reliées quand elles cohabitent dans un triplet. On mesure `β₀` à chaque seuil.

**Ce que ça donne** (`N = 12`) : `1 2 3 4 5 3 1 1 1 1 1 1 1`.
Ça **monte puis retombe** : chaque valeur nouvelle arrive seule, puis les liens se tissent.

**Ce que ça distingue :** 2 à 5 valeurs différentes. Faible.

## Couche B — médian (demi-rotation)  `[PROPOSITION]`

**Image.** Une couche, c'est une demi-rotation : on divise par deux, et ce qui ne se divise
pas part au centre.

**Ce que ça devient.** `Demi(a,b,c) = (⌊a/2⌋,⌊b/2⌋,⌊c/2⌋)`, centre `= Σ(a mod 2)`.
Les centres successifs sont les **chiffres binaires** de `N`.

**Ce que ça donne** (`N = 12`) : `0 0 1 1` — c'est `1100`, l'écriture binaire de 12.
`2,2,2 → 1,1,1` est le cas où le centre vaut 0 (et c'est exactement le **triangle médian**
quand les valeurs sont des longueurs de côtés : le périmètre est divisé par deux).

**Ce que ça distingue :** 1 à 2 valeurs différentes comme *profil*, mais la **suite** est un
code parfait de `N`.

## Couche C — intersection  `[PROPOSITION]`

**Image.** Une couche, c'est une famille de triangles ; deux triangles de la même couche sont
« collés » s'ils partagent deux valeurs.

**Ce que ça devient.** Pour chaque seuil `k`, on prend les triplets de maximum `≤ k` et on
mesure `β₀` et `β₁` du graphe d'intersection.

**Ce que ça donne** (`N = 12`, `β₀`) : `0 0 0 0 1 3 7 10 13 15 17 18 19`.
Monotone, régulier, et ça continue de croître.

**Ce que ça distingue :** 4 à 10 valeurs différentes. **Le plus riche des cinq.**

## Couche D — orbite  `[PROPOSITION]`

**Image.** Une couche, c'est un « coup » de distance : ce qu'on atteint en 0 transfert, en
1 transfert, en 2 transferts…

**Ce que ça devient.** Les tailles des couches du parcours en largeur du graphe des transferts,
depuis `(N,0,0)`.

**Ce que ça donne** (`N = 12`) : `1 2 3 4 5 6 7 8 9 10 11 12 13`.
Exactement `d+1` états à distance `d` : c'est la valeur maximale qui compte.

**Ce que ça distingue :** beaucoup de valeurs, mais linéaire : ne code que `N`.

## Couche E — composante  `[PROPOSITION]`

**Image.** Une couche, c'est un « monde séparé » : deux états sont dans la même couche s'ils
communiquent sans jamais violer une règle.

**Ce que ça devient.** Si la règle est « le pgcd ne change pas », le nombre de couches est
`1 + #{compositions de pgcd > 1}`, avec formule close par inversion de Möbius (cycle 14).

**Ce que ça donne** : `4, 7, 4, 14, 4, 16, 11, 25, 4, 38` pour `N = 3..12`.
Constant à `4` pour `N` premier.

**Ce que ça distingue :** un seul nombre par `N`, mais un nombre **arithmétique** (pgcd,
diviseurs, Möbius).

---

## Tableau de décision

| si tu veux que « couche » veuille dire… | choisis |
|---|---|
| « ce qui apparaît quand le seuil monte » | **A** |
| « ce qui se divise par deux » (ton 2,2,2 → 1,1,1) | **B** |
| « une famille de triangles qui se touchent » | **C** |
| « ce qu'on atteint en k transferts » | **D** |
| « un monde séparé, une classe » | **E** |

## Ce que je recommande, et pourquoi

**C comme définition principale, B comme opération.** C est la seule lecture qui produit un
profil riche et monotone (donc une vraie information par couche) ; B est la seule qui donne
un contenu exact à ta demi-rotation (chiffres binaires, triangle médian).

**A est un piège** : son profil monte puis retombe, ce qui donne l'illusion d'une structure
alors qu'il ne mesure que l'arrivée des valeurs.

## Ce qui reste à décider (une seule question)

**Quand tu dis « couche », tu penses à un NIVEAU (ça monte : A, C) ou à un MORCEAU (ça se
sépare : E) ou à un PAS DE CALCUL (ça se divise : B, D) ?**

Réponds « niveau », « morceau » ou « pas de calcul » — c'est tout ce qu'il me faut.
