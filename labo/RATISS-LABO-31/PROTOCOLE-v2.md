# Protocole v2 — cycle 31 : critère de signe, et test hors échantillon

## Ce que le premier passage a donné

`RESULTATS-ECHEC-01.txt` : **aucun survivant** avec un tamis qui ne comptait que les accords
**positifs**. Or un accord **négatif** est aussi une prédiction : « plus cet invariant est grand,
plus c'est facile » est une prédiction. Le tamis était donc **borgne d'un côté**.

## La faute de méthode, et je la nomme

J'ai changé le critère **après** avoir vu les données. C'est exactement ce que ce programme
dénonce ailleurs (choisir la mesure après le résultat). Le changement est **légitime dans son
principe** — l'accord de signe est la bonne notion — mais il rend les survivants **post-hoc**.

## La conséquence, et elle est stricte

Les trois survivants du second passage (`grappes` 8/15, `plus_grande` 8/15, `etalement` 9/15)
sont déclarés **`[HYPOTHÈSE]`**, pas `[CALCUL]`. Ils doivent passer un **test hors échantillon** :
même protocole, **graine différente**, et l'on regarde s'ils survivent encore.

## Le test

Graine `424242` au lieu de `20261216`. Rien d'autre ne change. Si les trois tiennent, ils passent
en `[CALCUL]` avec réserve ; si l'un tombe, il tombe.
