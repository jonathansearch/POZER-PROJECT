# Protocole v2 — cycle 11 : addendum de grammaire, décidé avant le premier lancement

Deux points durs rencontrés en écrivant le vérificateur, corrigés **avant** toute exécution.
Le protocole v1 reste la référence pour les programmes, les codes d'erreur et les cibles.

## 1. `aretes()` ne peut pas exprimer le graphe vide

Le lot de non-régression porte sur les **64** graphes étiquetés sur 4 sommets, dont le
graphe sans arête. Or `aretes()` sans argument ne dit pas combien de sommets existent. J'ai
donc ajouté un constructeur, et il rejoint la grammaire :

```text
vide(n)   -> Graphe   n sommets, aucune arête
```

Il ne change aucun compte : le cas `mask = 0` du lot utilise `vide(4)`.

## 2. Le contrôle `indice` du lot de non-régression est un test d'aiguillage

Le protocole v1 prévoyait `indice(P,(0,0))` comparé au moteur du cycle 08. Mais `(0,0)` est
un sommet de beaucoup de triangles : l'indice n'y est pas défini, et les deux appels
renverraient la même valeur *conventionnelle*. Le contrôle reste utile — il vérifie que le
parseur lit le point et l'aiguille vers le bon moteur — mais il ne prouve rien de
géométrique. Il est donc étiqueté **test d'aiguillage**, et la valeur mathématique de
l'indice est prouvée au cycle 08 (13 482 contrôles) et au cycle 10 (7 730 contrôles).

## 3. Comptes inchangés

`22 + 8 + 192 + 1 548 + 98 = 1 868`. Cible **1 868/1 868**, 0 échec.
