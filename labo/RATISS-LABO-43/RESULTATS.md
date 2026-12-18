# RATISS-LABO-43 — Le retournement, mesuré sur un vrai QPU

**RATISS Labs · cycle 43 · 18 décembre 2026**
Machine : **IQM Garnet** (20 qubits), via **Open Quantum**. Plan **Public**, file **standard**.
**9 circuits · 9 216 tirs · 18 Spark · solde final 65 Spark.**

> Attribution obligatoire (plan public) : Open Quantum — www.openquantum.com/citation

---

## 1. Résultats bruts — 9 circuits sur 9 conformes

| circuit | attendu | brut (le plus fréquent) | taux | Spark | job |
|---|---|---|---|---|---|
| `convention` | `1000` | `1000` | **94.1 %** | 2 | `2790fc08` |
| `aller_0_0` | `0000` | `0000` | **95.7 %** | 2 | `b7640a92` |
| `retour_0_0` | `0000` | `0000` | **91.2 %** | 2 | `e851e600` |
| `aller_0_1` | `0110` | `0110` | **88.7 %** | 2 | `584ec6ef` |
| `retour_0_1` | `0010` | `0010` | **85.3 %** | 2 | `1955e183` |
| `aller_1_0` | `0101` | `0101` | **88.1 %** | 2 | `d931d57b` |
| `retour_1_0` | `0001` | `0001` | **84.9 %** | 2 | `b316c474` |
| `aller_1_1` | `1011` | `1011` | **85.8 %** | 2 | `ac1352ef` |
| `retour_1_1` | `0011` | `0011` | **77.2 %** | 2 | `c514781e` |

**Dans les neuf cas, le résultat attendu est le plus fréquent.** Le taux est la
proportion de tirs qui donnent exactement la chaîne attendue.

---

## 2. Le cœur : `1 + 1`

**Aller** — conserver a et b, écrire 2 dans (q3,q2) :

| chaîne | tirs | part |
|---|---|---|
| `1011` | 879 | 85.8 % |
| `0101` | 28 | 2.7 % |
| `0011` | 27 | 2.6 % |
| `1001` | 25 | 2.4 % |
| `0110` | 16 | 1.6 % |
| `1010` | 14 | 1.4 % |

**Retour** — appliquer l'inverse, sans mesure intermédiaire :

| chaîne | tirs | part |
|---|---|---|
| `0011` | 791 | 77.2 % |
| `1011` | 67 | 6.5 % |
| `0010` | 38 | 3.7 % |
| `0111` | 28 | 2.7 % |
| `1010` | 24 | 2.3 % |
| `0101` | 23 | 2.2 % |

- **Aller** : `1011` = a=1, b=1, résultat=10 (2). **879 tirs sur 1 024.**
- **Retour** : `0011` = a=1, b=1, résultat=00. **791 tirs sur 1 024.**

**Ce que ça montre** : le circuit inverse ramène l'état aux entrées. `1011` → `0011`.
Le résultat a été écrit **puis défait**, et les entrées sont revenues intactes.

---

## 3. Ce que le bruit dit

| constat | chiffre |
|---|---|
| lecture d'un qubit seul | 94,1 % |
| additionneur seul (profondeur 17) | 85,8 % |
| aller-retour (profondeur 28) | 77,2 % |

Le circuit aller-retour est **deux fois plus profond** : il perd environ **9 points**.
C'est la décohérence, pas une erreur de logique. La chaîne attendue reste largement
en tête dans les deux cas.

**Le prix du couplage** : 5 portes en théorie → **23 portes** après routage sur Garnet,
avec des `T` et un `swap`. C'est ce qui explique l'écart avec 100 %.

---

## 4. Ce que ce test prouve — et ce qu'il ne prouve pas

**Il prouve** qu'un calcul réversible, qui conserve ses entrées, **tourne sur du
matériel réel** et **se déroule à l'envers** en revenant exactement à son point de départ.

**Il ne prouve pas** :

- ❌ un avantage quantique — aucun ;
- ❌ un mécanisme de contournement de P vs NP ;
- ❌ que la réversibilité est propre au quantique — elle existe aussi en classique
  (Bennett, Landauer). Ce qui est propre au quantique, c'est qu'elle est **imposée** ;
- ❌ que le quantique « ne peut pas effacer » — la mesure, l'initialisation et le bruit
  ne sont pas réversibles, et c'est exactement ce que le taux de 77 % mesure.

**La phrase juste** :

> « Une opération classique qui ne conserve que la somme perd l'information sur les
> entrées. Un circuit réversible peut conserver ces entrées et dérouler le calcul à
> l'envers — en classique comme en quantique. »

---

## 5. Coûts et traçabilité

| | |
|---|---|
| circuits | 9 |
| tirs | 1 024 par circuit, **9 216** au total |
| plan | Public, file standard |
| prix | **2 Spark par circuit**, 18 au total |
| solde | 83 → **65** Spark |
| identifiants | voir `resultats/tir-*.json` (un fichier par job) |
| comptages bruts | conservés tels quels, sans URL signée |

---

## 6. Prochaine étape : `47 + 83`

Le schéma naïf demande **21 qubits**, Garnet en a **20**. Mais ce calcul vaut pour ce
schéma précis : il ne prouve pas que *toute* implémentation dépasse 20 qubits.
Il faut une construction plus compacte — réutilisation de qubits, ou conservation
partielle des entrées. **À construire et compiler avant d'annoncer quoi que ce soit.**
