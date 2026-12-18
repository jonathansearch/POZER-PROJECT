# RATISS-LABO-43 — Aller et retour sur 4 qubits

**RATISS Labs · cycle 43 · 18 décembre 2026**
Machine : **IQM Garnet** (`iqm:garnet`, 20 qubits) — accès **Open Quantum**.

---

## 1. État

| | |
|---|---|
| accès | ✅ organisation **Jonathan Evina**, clé acceptée |
| crédits | **83 Spark** (vérifiés) |
| circuits | ✅ 9 écrits, transpilés et **vérifiés exactement** |
| devis | ✅ obtenu pour le contrôle de convention |
| tirs | ⏸ **aucun envoyé** — décision de plan attendue |

---

## 2. Trois contraintes de la plateforme, découvertes à l'essai

Ces trois points ont fait échouer les trois premières tentatives. Ils sont maintenant
traités par `pipeline.py`.

| # | contrainte | message reçu | traitement |
|---|---|---|---|
| 1 | **QASM 3**, pas QASM 2 | `Virtual qubit indices must start at 0` | export via `qiskit.qasm3` |
| 2 | les qubits doivent apparaître **dans l'ordre 0, 1, 2…** | idem | renumérotation par ordre d'apparition |
| 3 | **la machine ne transpile pas** | `2-qubit gate between qubits 0 and 2 is not on the live coupling map` | transpilation sur Garnet avant export |

> ⚠️ **Bug attrapé avant l'envoi** : la première génération plaçait les `measure`
> **avant** l'additionneur. La simulation ne l'avait pas vu (elle n'utilisait pas la
> mesure). Un garde-fou vérifie désormais que la mesure est la dernière instruction.

---

## 3. Les circuits, après transpilation sur Garnet

Les 8 circuits ont été **transpilés, renumérotés, puis re-simulés** : les chaînes
attendues sortent toujours à 100 %.

| circuit | portes | profondeur | attendu | simulé | |
|---|---|---|---|---|---|
| `aller_0_0` | 22 | 16 | `0000` | `0000` | ✅ |
| `retour_0_0` | 40 | 27 | `0000` | `0000` | ✅ |
| `aller_0_1` | 23 | 16 | `0110` | `0110` | ✅ |
| `retour_0_1` | 41 | 27 | `0010` | `0010` | ✅ |
| `aller_1_0` | 23 | 17 | `0101` | `0101` | ✅ |
| `retour_1_0` | 41 | 28 | `0001` | `0001` | ✅ |
| `aller_1_1` | **23** | **17** | **`1011`** | **`1011`** | ✅ |
| `retour_1_1` | **41** | **28** | **`0011`** | **`0011`** | ✅ |
| `convention` | 5 | 2 | `1000` | `1000` | ✅ |

**Ce que ça coûte en matériel** : le demi-additionneur fait 5 portes en théorie ; après
routage sur la carte de couplage de Garnet, il en fait **23**, avec des portes `T` et un
`swap`. La profondeur passe de 5 à 17. **C'est le prix du couplage**, et il faudra en
tenir compte pour lire les taux de succès.

---

## 4. Le devis réel

**1 circuit × 1 024 tirs** (contrôle de convention) :

| plan | prix | file | total |
|---|---|---|---|
| **Public** | 2 Spark | standard | **2 Spark** |
| Public | 2 | priorité (+2) | 4 Spark |
| **Privé** | 3 Spark | standard | **3 Spark** |
| Privé | 3 | priorité (+2) | 5 Spark |

> **Plan public = visibilité publique.** Les circuits et les résultats peuvent être
> visibles, et l'attribution au fournisseur est obligatoire. Le plan privé masque
> l'exécution.

**Extrapolation pour les 9 circuits** (prix unitaire supposé constant — **à reconfirmer
par un devis par lot**) :

| étape | circuits | Public | Privé |
|---|---|---|---|
| 1. contrôle de convention | 1 | 2 | 3 |
| 2. paire `1+1` (aller + retour) | 2 | 4 | 6 |
| 3. six circuits restants | 6 | 12 | 18 |
| **total** | **9** | **18** | **27** |

Sur 83 Spark, tout passe. Le plan public coûte 18 Spark au total.

---

## 5. Ordre des tirs (recommandé)

1. **Contrôle de convention** — `X` sur un qubit, attendu `1000`. Si le décodage est
   faux, **on s'arrête là** : aucune interprétation n'est possible.
2. **Paire `1+1`** — aller `1011`, retour `0011`. C'est le cœur de la démonstration.
3. **Six circuits restants** — seulement si 1 et 2 se décodent correctement.

---

## 6. Formulation scientifique — la phrase juste

> **« Une opération classique qui ne conserve que la somme perd l'information sur les
> entrées. Un circuit réversible peut conserver ces entrées et dérouler le calcul à
> l'envers — en classique comme en quantique. »**

**À ne pas dire :**

- ❌ « le quantique rend réversible » — la réversibilité existe aussi en classique ;
- ❌ « ça casse P vs NP » — ni avantage quantique, ni mécanisme de contournement ;
- ❌ « le quantique ne peut pas effacer » — la mesure, l'initialisation et le bruit
  ne sont pas réversibles.

---

## 7. Ce qui reste à décider

- **quel plan** : public (2 Spark, visible) ou privé (3 Spark, masqué) ;
- **quelle file** : standard (+0) ou priorité (+2) ;
- **quel périmètre** : le contrôle seul, la paire, ou les 9 circuits.

Rien ne part sans cet accord.
