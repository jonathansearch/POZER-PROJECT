# Protocole v2 — cycle 15 : mon contrôle était faux, pas le calcul

`RESULTATS-ECHEC-01.txt` : **30/50**, 20 échecs, tous sur « `β₀` décroissant » (candidats A et C).

## La faute est dans le protocole

J'avais écrit : « dans une filtration, `β₀` ne peut pas croître ». **C'est faux.** Une
filtration ajoute des **sommets** ; un sommet isolé qui apparaît crée une composante de plus.
Le profil A le montre sans ambiguïté, pour `N = 12` :

```text
k      = 0  1  2  3  4  5  6  7 ...
β₀(k)  = 1  2  3  4  5  3  1  1 ...
```

Il monte jusqu'à `k = 4`, puis retombe : les valeurs `0,1,2,3,4` apparaissent une à une
(chacune isolée, donc `β₀` augmente), puis les arêtes se multiplient et les composantes
fusionnent. C'est exactement le comportement d'une filtration avec sommets.

## La bonne propriété

À l'étape `k`, on ajoute `v_k` sommets (les valeurs nouvelles) et des arêtes. Donc

```text
β₀(k) ≤ β₀(k−1) + v_k
```

Pour A, `v_k = 1` (une valeur par étape) ; pour C, `v_k = #{triplets de maximum exactement k}`
(et `β₀` démarre à 0 quand la famille est vide). C'est cette inégalité qui est contrôlée en v2.

## Ce que l'échec a appris, et qui reste

Le profil A **monte puis descend** ; le profil C est monotone croissant et bien plus riche
(`4` à `10` valeurs distinctes). Ce n'est pas un détail : c'est un argument pour choisir C
plutôt que A comme définition de « couche ». Le bilan est conservé tel quel.
