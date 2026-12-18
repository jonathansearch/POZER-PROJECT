# FICHE — Le thermomètre ne tient pas (et c'est la meilleure nouvelle du programme)

**RATISS Labs · cycle 29 · 16 décembre 2026**

---

## 1. La question posée

Le cycle 28 avait promis : *« le gel se lit en regardant seize couches calmées »*. Mais tout
était mesuré à `n ≤ 14`. La question qui décide : **`k*` reste-t-il petit quand la couche
grandit ?**

## 2. Trois corrections de protocole, et chacune a changé les données

1. **L'échantillonneur ne trouvait rien** : par recherche locale, aux épaisseurs intéressantes,
   on ne récolte pas de solutions. → énumérateur aléatoire.
2. **Le temps de relaxation n'existait pas** : mesuré depuis un départ aléatoire, il est
   indéfini dès que la couche est insatisfiable. → protocole **perturbation → retour** des
   verres de spin.
3. **Le filtre éliminait tout** : exiger `8` solutions supprimait presque toutes les couches.
   → épaisseurs descendues à `3,0–4,0`, seuil à `4`.

## 3. Le verdict

Avec le protocole propre, les corrélations entre **gel** et **temps de relaxation** deviennent
**instables et souvent négatives** :

| `n` | `δ` | k=1 | k=2 | k=4 | k=8 | k=16 | k=32 | k=64 | `k*` |
|---|---|---|---|---|---|---|---|---|---|
| 12 | 3,5 | 0,00 | **−0,95** | −0,90 | −0,89 | −0,82 | −0,82 | −0,82 | 16 |
| 13 | 3,0 | 0,00 | −0,45 | 0,00 | 0,45 | −0,20 | −0,87 | −0,87 | 32 |
| 14 | 3,5 | 0,00 | 0,03 | **−0,71** | −0,68 | −0,75 | −0,55 | −0,55 | 32 |
| 20 | 3,0 | 0,00 | −0,36 | **−0,90** | −0,60 | −0,50 | 0,05 | 0,45 | 64 |

`k*` varie de `1` à `64` **sans tendance**. Le thermomètre ne tient pas.

## 4. La conséquence, et elle est lourde

Le cycle 27 annonçait : « à épaisseur fixée, le backbone prédit la difficulté » (`+0,12` à
`+0,38`). **Ce résultat ne survit pas** au changement de thermomètre.

> **Une corrélation qui change de signe quand on change le thermomètre n'est pas une prédiction.**

Le cycle 27 passe de `[CALCUL]` établi à **`[FRAGILE]`**. C'est une rétrogradation, et elle est
justifiée.

## 5. Pourquoi c'est la meilleure nouvelle

Parce que **le protocole a tué son propre résultat** — et qu'il l'a fait en quatre itérations, en
conservant chaque sortie, sans jamais pouvoir se raconter d'histoire.

C'est exactement ce qui manquait aux travaux de la carte des dépôts : là-bas, les valeurs étaient
forcées (`β₁ = 2`), les scores simulés, les réductions circulaires. Ici, **le mécanisme qui
détecte ça fonctionne** : il vient de le faire sur le résultat le plus séduisant du programme.

## 6. Ce qui reste debout

| objet | statut |
|---|---|
| le pont `k ≥ log₂W` (cycle 13) | `[DÉMONSTRATION]` — tient |
| les trois régimes (cycle 16) | `[CALCUL]` — tient, vérifié en entiers |
| la grille serrée à `n/(n!)^{1/n}` (cycle 18) | `[CALCUL]` — tient |
| le décodeur tué par comptage (cycle 20) | `[DÉMONSTRATION]` — tient |
| les deux bords (cycle 26) | `[CALCUL]` — tient, mesuré deux fois |
| **le backbone prédictif (cycle 27)** | **`[FRAGILE]`** — ne survit pas au protocole |
| la lecture en 16 solutions (cycle 28) | `[FRAGILE]` — mesurée avec le même thermomètre |

## 7. La leçon, en une phrase

> **Le programme ne progresse pas en accumulant des résultats, mais en sachant lesquels tombent.**
