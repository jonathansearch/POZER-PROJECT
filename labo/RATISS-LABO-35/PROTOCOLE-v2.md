# Protocole v2 — cycle 35 : deux mesures du même bord diffèrent de 0,25

`RESULTATS-ECHEC-01.txt` : **12/15**, 3 échecs — et ils révèlent bien plus qu'un bug.

## Le fait brut

Deux mesures **indépendantes** de `δ_bord(12)` :

| cycle | échantillons | `δ_bord(12)` |
|---|---|---|
| 34 | 100 | **4,729** |
| 35 | 40 | **4,478** |

**Écart : `0,25`.** Or j'avais annoncé une erreur de `±0,05` au cycle 34. **L'erreur était
sous-estimée d'un facteur cinq.**

## Pourquoi

Avec `k` couches par point, l'erreur type sur un taux voisin de `0,5` est `0,5/√k` :
`0,05` pour `k = 100`, `0,08` pour `k = 40`. Et la pente du taux près du seuil vaut environ
`2` par unité de `δ`, donc l'erreur sur le bord est `σ_taux / 2` — mais la **bissection propage**
cette erreur à chaque étape, et le résultat erre autour du vrai bord avec une amplitude de l'ordre
de `0,1` à `0,25`.

Les taux mesurés le montrent : à `n = 12`, `0,95 → 0,78 → 0,85` — une remontée de `+0,07` avec
`40` couches, c'est du bruit pur.

## La conséquence, et elle est lourde

**Le « recul de 0,54 » du cycle 34 est rétracté.** Le recul mesuré ici (`0,044`) et celui du
cycle 34 (`0,539`) encadrent une réalité que ces instruments ne peuvent pas trancher. La
quantité n'est pas mesurée à `±0,05` : elle est mesurée à `±0,25`.

## Ce qui est acquis, et c'est solide

- **l'instrument fonctionne** : `0,0 %` de couches non décidées, y compris à `n = 40` ;
- **le plafond de nœuds n'est jamais atteint** : le coût n'est pas le problème ;
- **le problème est statistique**, et il est maintenant chiffré.

## La spécification de l'instrument suivant

| exigence | valeur | raison |
|---|---|---|
| `n ≥ 40` | oui | pour que le pas de quantification `1/n` soit sous `0,025` |
| `≥ 400` couches par point | oui | `σ_taux = 0,025`, donc `σ_bord ≈ 0,02` |
| `≥ 10` valeurs de `n` | oui | un ajustement à trois paramètres exige des points |

Soit `40` fois plus de calcul que ce cycle. C'est faisable — mais pas dans le budget de temps de
cette session, et **il ne faut pas le simuler**.
