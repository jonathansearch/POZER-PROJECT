# Protocole — cycle 29 : le thermomètre tient-il en grand ?

## L'enjeu, dit sans détour

Le cycle 28 a montré qu'avec `16` solutions on lit le gel aussi bien qu'en énumérant tout. Mais
tout était mesuré à `n ≤ 14`. **La question qui décide de tout :** le nombre de lectures
nécessaires, `k*`, reste-t-il **petit quand la couche grandit** ?

- si `k*` reste borné → **on a un thermomètre**, utilisable en grand ;
- si `k*` croît comme `n` → **c'était un mirage**, une illusion de petite taille.

Pas de milieu. C'est la mesure qui tranche.

## Le dispositif

`n = 12..20`, épaisseur `δ = 4,0 ; 4,5 ; 5,0`, `6` instances par point. Pour chaque couche :

- `64` solutions tirées par redémarrages de recherche locale (dédoublonnées) ;
- estimations **emboîtées** du gel pour `k = 1, 2, 4, 8, 16, 32, 64` ;
- temps de relaxation par une course réussie ;
- corrélation de rang avec le temps, **par (n, δ)** ;
- `k*` = plus petit `k` tel que la corrélation soit à `0,05` de celle obtenue à `k = 64`.

## Lots

- **A** (972) : l'estimation décroît à chaque ajout (tirages emboîtés).
- **B** (162) : le nombre de solutions **distinctes** trouvées croît avec le nombre de
  redémarrages (contrôle de l'échantillonnage).
- **C** (1) : **`k*` ne double pas** entre `n = 12` et `n = 20`. C'est le test décisif.

## Cible, commande

- Total : `1135`. Cible **1135/1135**.
- Commande : `python RATISS-LABO-29/thermometre_en_grand.py`, CPU, < 280 s.
