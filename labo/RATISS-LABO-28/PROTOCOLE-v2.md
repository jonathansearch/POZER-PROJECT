# Protocole v2 — cycle 28 : l'estimateur doit ajouter, pas retirer

`RESULTATS-ECHEC-01.txt` : **638/642**, 4 échecs sur la monotonie, et un compte de contrôles faux.

## Faute 1 — échantillons indépendants au lieu d'imbriqués

Pour chaque `k`, je tirais **`k` nouvelles solutions**. Deux tirages indépendants ne sont pas
emboîtés, donc `est(4)` peut dépasser `est(2)` : la monotonie n'a aucune raison de tenir.

C'est une faute de définition : l'estimateur convergent doit **ajouter** des solutions, pas
retirer. Correction : un seul tirage de `32` solutions, puis les préfixes `1, 2, 4, 8, 16, 32`.
La monotonie devient alors une **propriété** et non une espérance.

## Faute 2 — cible fixée à 444 pour un nombre de couches variable

Je comptais `11` contrôles par couche utilisable, mais le nombre de couches utilisables
(satisfiables et calmées) varie. La cible devient **`11 × nombre de couches utilisables`**,
calculée à l'exécution et vérifiée comme telle.

## Ce que la mesure dit déjà, et c'est le résultat

| `δ` | exact | k=1 | k=2 | k=4 | k=8 | k=16 | k=32 |
|---|---|---|---|---|---|---|---|
| 4,0 | +0,279 | 0,000 | +0,142 | +0,195 | +0,259 | **+0,279** | +0,279 |
| 4,5 | +0,252 | 0,000 | +0,365 | +0,311 | +0,238 | **+0,252** | +0,252 |
| 5,5 | +0,359 | 0,000 | +0,359 | +0,359 | +0,359 | **+0,359** | +0,359 |

`k = 1` donne `0,000` : une seule solution gèle **tout**, l'estimation est constante et ne dit
rien. Dès `k = 16`, la corrélation **égale celle du backbone exact**. **Seize solutions
suffisent à lire le gel.**
