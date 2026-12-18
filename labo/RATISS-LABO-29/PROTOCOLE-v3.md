# Protocole v3 — cycle 29 : le temps de relaxation n'existait pas

`RESULTATS-ECHEC-02.txt` : **119/119** mais **aucun** groupe — donc aucune conclusion.

## La faute, et elle est la même qu'au cycle 26

Je mesurais le temps de relaxation par une course **depuis un point de départ aléatoire**. Or,
dès `δ ≥ 4,0`, la plupart des couches sont **insatisfiables** : aucune course n'aboutit, le temps
n'existe pas, et tout est écarté.

Un temps de relaxation ne se mesure que sur un système **qui peut relaxer**. J'ai refait l'erreur
que le cycle 26 avait identifiée — sous une autre forme.

## La correction : le protocole des verres de spin

**Perturber une solution connue, mesurer le retour.** On part d'une solution trouvée par
l'énumérateur, on retourne `n/5` polarités au hasard, puis on compte les transferts nécessaires
pour retrouver **une** solution. Ce temps est **toujours défini** dès qu'une solution existe, et
c'est exactement le protocole de *propagation du dommage* des verres de spin.

## Ce qui ne change pas

Les lots, la cible, le domaine. Ce qui change encore : **ce qu'on mesure**. Trois protocoles
auront été nécessaires, et les trois sont conservés.
