# Protocole v4 — cycle 22 : j'ai écrit une tautologie dans le contrôle

`RESULTATS-ECHEC-02.txt` affichait **4000/4000** — et pourtant un de mes contrôles ne vérifiait
rien :

```python
if cone(f):
    check(b == (1, 0, 0), 'A: lemme du cône')
else:
    check(True, 'A: non-cône (aucune contrainte)')     # <- tautologie
```

Comme **1 seule** instance sur 2000 est un cône, le lot A comptait 1999 contrôles vides. C'est
la même faute que celle dénoncée au cycle 16 (`. . . or True`) : **un contrôle qui simule la
vérification**.

## Le remplacement

Lot A devient un **contrôle croisé réel, toujours applicable** : `β₀` calculé par le moteur
(`n − rang ∂₁` sur `F₂`) doit égaler `β₀` calculé par un parcours en largeur indépendant. Les
deux algorithmes n'ont rien en commun, et le contrôle porte sur les 2000 instances.

Le lemme du cône reste en **diagnostic**, pas en contrôle : 1 instance sur 2000.

## Ce qui ne change pas

Les 4000 contrôles, la cible, la population (641 satisfaisables, 1359 insatisfiables), et le
résultat scientifique : **4 signatures, 3 collisions mixtes → la loi 1 est réfutée**.
