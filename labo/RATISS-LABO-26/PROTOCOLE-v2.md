# Protocole v2 — cycle 26 : le thermomètre ne lit que sur les couches calmables

`RESULTATS-ECHEC-01.txt` : **26/44**, 18 échecs.

## L'erreur de concept, pas de code

Je comptais le nombre de transferts **sur toutes** les instances. Or, au-delà du bord, la
couche est **impossible** : aucune suite de transferts ne la calme, et la recherche touche
systématiquement le plafond `10·n`. Le « pic » mesuré était donc **le plafond**, pas un temps
de relaxation :

```text
δ = 6,0 : 240 transferts à n = 24  =  10 × 24  (plafond atteint)
```

C'est une erreur de physique élémentaire : **un temps de relaxation n'est défini que pour un
système qui peut relaxer.** Sur une couche impossible, il n'y a pas de relaxation — il y a
absence de solution.

## La correction

Deux mesures séparées :

- **temps de relaxation** : moyenne des transferts **sur les seules instances satisfiables**
  (c'est la grandeur comparable au temps de relaxation d'un système physique) ;
- **noyau dur** : fraction des instances **satisfiables** que la recherche locale ne calme pas
  sous le plafond. C'est la « difficulté résiduelle » — et c'est elle qui doit exploser au bord.

Tolérance de monotonie du taux : `2/25` (bruit d'échantillonnage), `K = 25` instances par point,
`n = 10..22`.

## Ce qui ne change pas

Les lots, la cible `44`. Ce qui change : **ce qu'on mesure**. Et c'est le cœur du cycle.
