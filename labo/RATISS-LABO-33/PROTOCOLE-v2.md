# Protocole v2 — cycle 33 : deux fautes d'instrument

`RESULTATS-ECHEC-01.txt` : `TypeError` sur un `None` dans un format, **et** un calcul
d'étiquettes tordu.

## Faute 1 — l'invariant constant n'a pas de seuil

Pour l'invariant `constant`, toutes les valeurs sont égales : il n'existe **aucun** seuil
séparable, `meilleur_seuil` rend `None`, et le formatage plante. C'est **normal** : un invariant
constant ne peut rien séparer. Le code doit le traiter comme tel (exactitude `0,5`), pas planter.

## Faute 2 — les étiquettes par cellule étaient calculées par soustraction d'index

```python
etiquettes.append(1 if rangs[(cell, k - sum(len(v) for c2, v in ...))] >= 2/3 else 0)
```

C'est une arithmétique d'index fragile, qui suppose que l'ordre des cellules est trié. Elle
« marchait » par accident. Réécrite : on mémorise l'indice **dans la cellule** au moment de la
collecte, puis on classe.

## Ce qui ne change pas

Les lots, la métrique, la séparation entraînement/test, la cible.
