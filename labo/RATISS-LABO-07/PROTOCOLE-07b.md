# Protocole 07b — le départage des simplexes change-t-il le code-barres ?

## Question née d'une affirmation fausse

Dans `PROTOCOLE-v2.md` j'ai écrit que le nombre de barres `[b,b)` « dépend de l'ordre de
départage des simplexes de même valeur ». C'est une affirmation à tester, pas à croire.

## Modèle et test

- Graphe simple à 5 sommets, poids de sommets et d'arêtes tirés dans `{0,1,2}`, graine
  fixée par le numéro du cas (aucun hasard non reproductible).
- Référence : ordre `(naissance, dimension, nom)`.
- Variantes : 5 ordres aléatoires **à l'intérieur** des simplexes de même
  `(naissance, dimension)`, graines `0..4`.
- Comparaison de deux quantités : le code-barres **positif** et le **nombre total de
  barres nulles** (multiplicité comprise).

## Prédiction fixée avant exécution

Si l'argument de rang est correct — `naissances_k(t)` et `morts_k(t)` s'expriment par les
sauts de rang de `∂_k` et `∂_{k+1}`, donc sont fixés par le complexe à chaque seuil — alors
**les deux quantités sont invariantes**, y compris le nombre de barres nulles. Cible :
**300/300 cas sans divergence** (1 contrôle par cas, comparaison globale).

Contrairement à ce que j'avais écrit, la partie nulle du code-barres serait donc canonique,
mais **sans information** : elle ne contribue à aucun `β_k(t)`. Ce qui reste vrai est plus
faible et plus utile : seul `Barres^{>0}` porte l'information du module.

Commande : `python RATISS-LABO-07/invariance_departage.py`. CPU, < 120 s.
