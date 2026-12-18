# Protocole v2 — cycle 16 : mon simulateur d'arbre était faux

`RESULTATS-ECHEC-01.txt` : **242/253**, 11 échecs, tous `B1` (construction de l'arbre en
dimension 1).

## La faute

Mon simulateur exigeait que chaque point de `S` tombe dans une feuille **bornée des deux
côtés** :

```python
feuilles.append((lo, hi, lo is not None and hi is not None and ...))
```

Or la **première** feuille est `(−∞, c₁)` et la **dernière** `(c_{W−1}, +∞)` : `lo` ou `hi`
vaut `None`. Le point `0`, qui est dans la première feuille, était donc rejeté. Ce n'est pas
la borne qui était fausse, c'est le simulateur.

## La correction

Une feuille est un intervalle `(lo, hi)` où `None` vaut `−∞` ou `+∞`. Un point est dans la
feuille si `(lo is None or lo < x) and (hi is None or x < hi)`. L'arbre est correct si chaque
point de `S` est dans **exactement une** feuille, et si aucune feuille ne contient deux
points de `S`.

Deuxième correction : mon contrôle `B2` contenait `... or True`, c'est-à-dire **une tautologie
déguisée en contrôle**. Remplacé par un vrai contrôle : `W−1` est le plus petit `k` tel que
`k+1 ≥ W`.

## Ce que le lot A montre déjà, et qui reste

La table des régimes est le résultat du cycle, et elle est nette :

| `n` | `W = 10⁴` | borne de comptage | borne d'arrangement |
|---|---|---|---|
| 1 | 10 000 | 14 | **9 999** |
| 2 | 10 000 | 14 | **141** |
| 3 | 10 000 | 14 | **40** |
| 5 | 10 000 | 14 | **18** |
| 8 | 10 000 | 14 | 14 |

Plus la dimension est petite, plus l'arrangement mord. En dimension 8, les deux bornes
coïncident : on retombe sur le logarithmique. **C'est la transition de régime**, et c'est la
première explication structurelle du mur.
