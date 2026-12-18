# Protocole préfixé — cycle 13 : le pont `invariant → borne inférieure` (Ben-Or)

## La question, et pourquoi elle n'est pas P vs NP

P vs NP ne se teste pas par le calcul : il porte sur toutes les tailles. Une formalisation
nouvelle ne vaut donc rien seule ; elle vaut si elle produit un **théorème de pont** :

```text
si cet invariant est grand, alors aucun algorithme de ce modèle ne peut être court
```

Ce cycle construit le **premier étage** de ce pont, là où il existe déjà et où il est
démontrable en cinq lignes : le théorème de Ben-Or sur les arbres de décision linéaires.
Objectif : que le langage RATISS **calcule exactement** l'invariant qui force la borne.

## Énoncé et preuve `[DÉMONSTRATION]`

Soit `S ⊆ ℝ^n` et `W(S)` le nombre de composantes connexes de `S`. Soit `T` un arbre de
décision **linéaire** de profondeur `k` décidant l'appartenance à `S` (chaque test est le
signe d'une fonction affine).

1. Chaque feuille est l'intersection de `k` demi-espaces ouverts : elle est **convexe**, donc
   connexe.
2. Les feuilles sont deux à deux disjointes et recouvrent `ℝ^n`.
3. Une composante connexe `C` de `S` est contenue dans une seule feuille : sinon `C` serait
   réunion de deux morceaux disjoints ouverts dans `C`, ce qui contredit sa connexité.
4. Donc `W(S) ≤ 2^k`, c'est-à-dire

```text
k ≥ log₂ W(S)
```

C'est le pont : **un nombre entier calculable minore une ressource de calcul**. Le cas
algébrique général (degré `d`) est de Ben-Or 1983 et donne `k = Ω(log W)` ; on le cite
`[SOURCE]` sans l'utiliser, la preuve ci-dessus étant celle du cas linéaire.

## Lots fixés avant exécution

### Lot A — `W` pour un ensemble de racines, calculé exactement (889 contrôles)

`W({x : p(x)=0})` = nombre de racines réelles **distinctes**. On l'obtient sans flottant par
la **suite de Sturm** sur `ℚ` (division euclidienne exacte, variations de signe en `±∞`).

- **A1** : les `210` multensembles de `4` racines prises dans `{−3,…,3}` (`C(10,4)`), avec
  `p = ∏(x−r_i)` ; `W` attendu = nombre de valeurs distinctes. `210` contrôles.
- **A2** : les `648` trinômes `a x²+b x+c` avec `a ∈ {−4..4}\{0}`, `b,c ∈ {−4..4}` ;
  comparaison avec le moteur du cycle 03 (`equations.solve`), indépendant. `648` contrôles.
- **A3** : `(x²+1)^k` pour `k = 1..5` : `W = 0`. `5` contrôles.
- **A4** : `(x−1)^k` pour `k = 1..6` : `W = 1` (racines confondues). `6` contrôles.
- **A5** : `20` trinômes comparés au **texte** rendu par le moteur du cycle 03
  (`run('equation P a b c\nresoudre P')`), pour vérifier l'accord au niveau du langage.
  `20` contrôles.

### Lot B — familles à `W` exact et croissant (71 contrôles)

Pour chaque famille, on **exhibe** un témoin exact par composante candidate : cela prouve
`W ≥ N`. La majoration `W ≤ N` est la preuve, pas un calcul — c'est dit clairement.

- **B1 — motifs de signes** : `S_n = {x : ∏ x_i ≠ 0}`, `W = 2^n`, témoins `x_i = ±1`.
  `n = 1..10`, `3` contrôles par `n` : les `2^n` témoins vérifient la condition (exact),
  les témoins sont deux à deux distincts, `W = 2^n`. `30`.
- **B2 — ordres** : `S_n = {x : tous les x_i distincts}`, `W = n!`, témoins = permutations de
  `(1,…,n)`. `n = 1..7`, `3` contrôles. `21`.
- **B3 — combiné** : `S_n = {x : distincts et non nuls}`, `W = n!·2^n`. `n = 1..5`,
  `2` contrôles (témoins, valeur). `10`.
- **B4 — arithmétique du pont** : pour `n = 1..10`, la borne certifiée
  `⌈log₂ W⌉ = bit_length(W−1)` est l'entier annoncé par la formule. `10`.

### Lot C — cohérence du pont contre de vrais algorithmes (30 contrôles)

Pour `n = 2..16`, deux algorithmes corrects de tri par comparaisons (tri par insertion et
tri par fusion) doivent coûter **au moins** la borne : `⌈log₂(n!)⌉ ≤ coût`. Si le calcul de
`W` était faux (trop grand), cette inégalité casserait. `2 × 15 = 30`.

## Livrables écrits (hors bilan de contrôles)

1. `FICHE-PONT-BEN-OR.md` : l'énoncé, la preuve, les tables exactes, et **ce qu'il faudrait**
   pour passer des arbres de décision aux circuits — c'est-à-dire la vraie question.
2. `CHECKLIST-BARRIERES.md` : les trois barrières (relativisation, preuves naturelles,
   algébrisation), trois questions à poser à toute idée neuve, et le verdict pour Ben-Or.

## Cible, commande, ressources

- Total fixé : `889 + 71 + 30 = 990`. Cible **990/990**, 0 échec, calcul exact.
- Commande : `python RATISS-LABO-13/pont_ben_or.py`, CPU, < 120 s.
- Aucun moteur existant n'est modifié : les cycles 03 et 07 sont importés tels quels.
