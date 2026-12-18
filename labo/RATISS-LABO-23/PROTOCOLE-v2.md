# Protocole v2 — cycle 23 : décalage d'indice dans mon helper

`RESULTATS-ECHEC-01.txt` : `KeyError: 0` au lot A2.

## La faute

```python
def degres(voisins, n):
    return [len(voisins(i)) for i in range(n)]     # 0 .. n-1
```

alors que les sommets du chemin sont `1 .. n`. Le helper itérait donc sur un sommet qui
n'existe pas. Correction : lui passer la liste des sommets au lieu d'un entier.

## Ce qui ne change pas

Les 130 contrôles, les lots, la cible. C'est une faute d'instrument, pas de mathématiques.
