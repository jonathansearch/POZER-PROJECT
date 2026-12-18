# RATISS-LABO-43 — Aller et retour sur 4 qubits

**RATISS Labs · cycle 43 · 18 décembre 2026**
Machine visée : **IQM Garnet** (20 qubits).

---

## 1. État : circuits prêts et vérifiés, tir bloqué

| | |
|---|---|
| **circuits** | écrits, vérifiés exactement en simulation |
| **devis** | calculé (8 circuits, 8 192 tirs) |
| **prix** | **non supposé** — à confirmer par la plateforme |
| **tir** | **bloqué** : aucun accès Open Quantum dans cet environnement |

**Le blocage, précisément.** Cet environnement ne contient que le fichier `sdk-key`
(`client_id` / `client_secret`). Or :

- `resonance.meetiqm.com` redirige vers `resonance.iqm.tech` ;
- l'ancien point d'authentification `/auth/realms/iqm/...` renvoie vers la page d'accueil ;
- **toutes** les routes de l'API répondent `401 unauthorized`.

Il faut donc un **jeton déjà émis** (bouton *token* dans la console), déposé dans
`/workspace/project/iqm-token.txt`. Aucun secret n'est affiché ni versionné.

---

## 2. Vérification exacte — les 8 circuits

Convention : `q0=a`, `q1=b`, `q2`=bit bas du résultat, `q3`=bit haut.
Chaînes lues dans l'ordre Qiskit **q3 q2 q1 q0**.

| a | b | a+b | ALLER attendu | obtenu | RETOUR attendu | obtenu | ok |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | `0000` | `0000` | `0000` | `0000` | ✅ |
| 0 | 1 | 1 | `0110` | `0110` | `0010` | `0010` | ✅ |
| 1 | 0 | 1 | `0101` | `0101` | `0001` | `0001` | ✅ |
| 1 | 1 | 2 | **`1011`** | **`1011`** | **`0011`** | **`0011`** | ✅ |

**Les deux valeurs demandées sont reproduites exactement** : `1011` pour l'aller,
`0011` pour l'aller-retour.

L'additionneur est un **demi-additionneur réversible** :

```
q2 <- a XOR b        (bit bas)
q3 <- a AND b        (retenue)
```

Chaque porte est sa propre inverse, donc **l'inverse = les mêmes portes à l'envers**.
Aucune porte n'efface.

---

## 3. Contrôle de convention — à passer en premier sur le QPU

Circuit : `X` sur `q3` seul. État exact attendu : **`1000`**.

Si le QPU renvoie autre chose que `1000`, sa lecture est dans un autre ordre et
**il faut retourner les chaînes avant toute interprétation**. Ce circuit est
envoyé automatiquement en tête de série par `soumettre.py --confirmer`.

---

## 4. Le devis

| | |
|---|---|
| circuits | **8** (4 paires × aller/retour) |
| tirs par circuit | **1 024** |
| tirs au total | **8 192** |
| qubits par circuit | 4 |
| portes au total | 76 |
| profondeur max | 8 |

**Le prix n'est pas supposé.** Le premier tir (2 Spark pour 1 024 mesures) était un
autre circuit ; le tarif ne se transpose pas. **À faire confirmer par la plateforme**
avant envoi, ainsi que le plan (public / privé).

---

## 5. ⚠️ Point dur trouvé : `47 + 83` ne tient pas sur Garnet

| | bits |
|---|---|
| a = 47 | 6 |
| b = 83 | 7 |
| somme = 130 | 8 |
| **total naïf** | **21 qubits** |
| **Garnet** | **20 qubits** |

**Marge : −1.** Le schéma naïf (entrées conservées + résultat séparé) **ne passe pas**.
Il faut soit réutiliser des qubits, soit changer la façon de conserver les entrées.
**À construire et compiler avant d'affirmer quoi que ce soit.**

---

## 6. Formulation scientifique — la phrase juste

> **« Une opération classique qui ne conserve que la somme perd l'information sur
> les entrées. Un circuit réversible peut conserver ces entrées et dérouler le
> calcul à l'envers — en classique comme en quantique. »**

**Ce qu'il ne faut pas dire :**

- ❌ « le quantique rend le calcul réversible » — la réversibilité existe aussi en
  classique (Bennett, Landauer) ;
- ❌ « ça casse P vs NP » — ce test ne prouve **ni avantage quantique ni mécanisme**
  de contournement ;
- ❌ « le quantique ne peut pas effacer » — les portes idéales sont réversibles,
  mais **la mesure, l'initialisation et le bruit ne le sont pas**.

---

## 7. Ce qui est prêt / ce qui manque

**Prêt**
- `aller_retour.py` — les 8 circuits + vérification exacte + contrôle de convention + budget qubits
- `soumettre.py` — devis d'abord, tir seulement avec `--confirmer`
- `resultats/SIMULATION.txt`, `resultats/DEVIS.txt`

**Manque**
- le **jeton** (`/workspace/project/iqm-token.txt`)
- le **prix confirmé** et le **plan** (public/privé)
- l'accord explicite pour dépenser les crédits
