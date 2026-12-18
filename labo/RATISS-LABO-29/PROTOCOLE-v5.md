# Protocole v5 — cycle 29 : la cible était une sur-estimation, et le résultat tue le cycle 27

`RESULTATS-ECHEC-04.txt` : **712/712 contrôles réussis**, mais la cible annoncée (`1135`)
supposait que les `27` groupes survivraient. Il en reste `11`. La cible fixe est **abandonnée** :
elle mesurait ma capacité à garder des données, pas la validité de la mesure.

## Le résultat, et il est dérangeant

Avec le protocole **perturbation → retour** (celui des verres de spin), les corrélations entre
gel et temps de relaxation deviennent **instables et souvent négatives** :

| `n` | `δ` | `k=1` | `k=2` | `k=4` | `k=8` | `k=16` | `k=32` | `k=64` | `k*` |
|---|---|---|---|---|---|---|---|---|---|
| 12 | 3,5 | 0,00 | **−0,95** | −0,90 | −0,89 | −0,82 | −0,82 | −0,82 | 16 |
| 13 | 3,0 | 0,00 | −0,45 | 0,00 | 0,45 | −0,20 | −0,87 | −0,87 | 32 |
| 14 | 3,5 | 0,00 | 0,03 | **−0,71** | −0,68 | −0,75 | −0,55 | −0,55 | 32 |
| 20 | 3,0 | 0,00 | −0,36 | **−0,90** | −0,60 | −0,50 | 0,05 | 0,45 | 64 |

`k*` varie de `1` à `64` sans tendance. **Le thermomètre ne tient pas.**

## Ce que cela signifie pour le cycle 27

Le cycle 27 annonçait : « à épaisseur fixée, le backbone prédit la difficulté » (corrélations
`+0,12` à `+0,38`). Ce résultat **ne survit pas** au changement de thermomètre : avec un temps de
relaxation mesuré par perturbation, les corrélations deviennent négatives.

**Une corrélation qui change de signe quand on change le thermomètre n'est pas une prédiction.**

## Ce qui reste

La **procédure** : comparer des invariants à épaisseur fixée, avec un temps de relaxation
contrôlé, et **vérifier la robustesse au protocole**. C'est elle qui a produit le verdict. Le
cycle 27 devient `[FRAGILE]` et non `[CALCUL]` établi.
