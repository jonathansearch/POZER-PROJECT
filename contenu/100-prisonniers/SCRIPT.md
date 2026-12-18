# Les 100 Prisonniers — script de tournage

**Format** : vertical 9:16 (1080 × 1920) · **Durée cible** : 56 s · **Voix off** : 134 mots
**Fichiers** : `prisonniers.py` (le code) · `cycles.py` (génère les schémas) · `cycles-ok.png` · `cycles-ko.png`

---

## 1. Script mot à mot

| # | temps | à l'écran | voix off |
|---|---|---|---|
| 1 | 0,0 – 3,5 | Fond noir. Le chiffre `7,89 × 10⁻²⁹` seul, très grand, blanc. | « Cent prisonniers. Cent boîtes. Une chance sur deux puissance cent de survivre. » |
| 2 | 3,5 – 7,5 | Le chiffre rétrécit et monte en haut de l'écran. | « Avec une seule règle, ils vont multiplier cette chance par quatre fois dix puissance vingt-neuf. » |
| 3 | 7,5 – 10,0 | Terminal vide, curseur qui clignote. | « Je te le prouve maintenant. » |
| 4 | 10,0 – 16,0 | **Schéma A** : 6 boîtes, la règle s'anime. | « La règle : chacun commence par la boîte qui porte son numéro. Puis il suit le numéro qu'il trouve. Cinquante ouvertures. Pas une de plus. » |
| 5 | 16,0 – 21,0 | Le code défile dans le terminal. | « Je simule cinquante mille parties. » |
| 6 | 21,0 – 24,0 | La commande part. Attente. | « Chercher au hasard… » |
| 7 | 24,0 – 26,0 | Sortie : `au hasard : 0.00 %` | « Zéro. » |
| 8 | 26,0 – 31,0 | Deuxième ligne, 5 s de calcul. | « Maintenant, suivre la boucle. » |
| 9 | 31,0 – 33,0 | Sortie : `la boucle : 31,18 %` | *(silence — laisser respirer 2 s)* |
| 10 | 33,0 – 45,0 | **Schéma B** : anneau vert, puis anneau rouge. | « Pourquoi ? Les numéros forment des cycles. Si le plus long cycle fait cinquante boîtes ou moins, les cent trouvent. S'il en fait cinquante et une, aucun ne trouve. Tout tient à une seule boucle. » |
| 11 | 45,0 – 52,0 | Les deux anneaux côte à côte. | « Ils ne sont pas plus malins. Ils n'ont pas plus de chance. Ils ont changé la structure du problème. » |
| 12 | 52,0 – 58,0 | Retour sur les deux chiffres. Noir. | « Le hasard n'a pas bougé. C'est le chemin qui a changé. » |

**Notes de montage**
- Le silence de l'étape 9 est **le moment le plus important**. Ne le coupe pas.
- Coupe sèche entre 7 et 8 (chiffre → terminal).
- Garde le terminal en police monospace, taille maximale, fond sombre.

---

## 2. Le code à l'écran — `prisonniers.py`

```python
import random

def trouve(boites, p, limite=50):
    k = p                              # on commence par SA boîte
    for _ in range(limite):
        if boites[k] == p:             # trouvé
            return True
        k = boites[k]                  # on suit le numéro
    return False

def partie(boucle, n=100, limite=50):
    boites = list(range(n))
    random.shuffle(boites)
    if boucle:
        return all(trouve(boites, p, limite) for p in range(n))
    return all(p in random.sample(boites, limite) for p in range(n))

N = 50000
print(f"au hasard : {sum(partie(False) for _ in range(N)) / N * 100:.2f} %")
print(f"la boucle : {sum(partie(True) for _ in range(N)) / N * 100:.2f} %")
```

**Ce que ça affiche** (mesuré, 4,8 s) :

```
au hasard : 0.00 %
la boucle : 31.24 %
```

**Valeurs de référence** — à mettre en description, pas à l'écran :

| | valeur |
|---|---|
| probabilité du pur hasard | 1 / 2¹⁰⁰ = **7,89 × 10⁻³¹** = 7,89 × 10⁻²⁹ % |
| probabilité de la boucle (exacte) | **31,183 %** |
| facteur gagné | **3,95 × 10²⁹** |

Le script donne entre 31,0 et 31,5 % selon le tirage. C'est normal (50 000 essais).
Si un commentateur chipote : la valeur exacte est `1 − Σ(1/k)` pour k de 51 à 100.

---

## 3. Schéma A — la règle (10 → 16 s)

**6 boîtes**, carrés de 150 × 150 px, centrées à `y = 900`, écart 30 px.
Numéro de boîte **au-dessus** en gros. Contenu **à l'intérieur**.

| boîte | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| contient | **3** | **1** | **5** | **6** | **2** | **4** |

**Animation — prisonnier n°1** (en vert) :
```
ouvre 1 → trouve 3 → ouvre 3 → trouve 5 → ouvre 5 → trouve 2 → ouvre 2 → trouve 1  ✓
```
4 ouvertures. Deux boucles visibles : **(1 → 3 → 5 → 2 → 1)** et **(4 → 6 → 4)**.

**Animation — prisonnier n°4** (en bleu) : `ouvre 4 → trouve 6 → ouvre 6 → trouve 4` ✓
2 ouvertures.

**Ce que le spectateur doit comprendre en 6 s** : *on ne cherche pas au hasard, on suit
une chaîne. Et cette chaîne finit toujours par revenir.*

---

## 4. Schéma B — les cycles (33 → 45 s)

Généré par `cycles.py` — **ne pas dessiner à la main**.

**Géométrie**
- 100 points sur un cercle, rayon 340 px, centre (540, 960).
- Point 0 **en haut**, sens horaire.
- Une flèche relie chaque boîte au numéro qu'elle contient.

**Les deux images**

| fichier | plus long cycle | couleur | conséquence |
|---|---|---|---|
| `cycles-ok.png` | **50** | vert | les 100 trouvent |
| `cycles-ko.png` | **55** | rouge | aucun ne trouve |

**La ligne pointillée verticale** = la limite : 50 ouvertures = la moitié du cercle.

**Le message visuel, en une phrase** :

> Le vert s'arrête **pile sur la ligne**. Le rouge **la dépasse**.

C'est tout le théorème, en une image. Pas besoin d'expliquer les maths.

---

## 5. Prompt voix off

À coller dans un outil de synthèse (ElevenLabs, etc.).

```
Voix : homme, français, 25-35 ans. Ton de vulgarisation confiante, pas
professorale. Débit 150-160 mots/minute. Voix posée, légèrement grave.

Style : on explique quelque chose de troublant à un ami intelligent.
Pas de surjeu, pas d'enthousiasme forcé. De la précision, avec une pointe
de malice sur les chiffres absurdes.

Emphase :
- « quatre fois dix puissance vingt-neuf » : appuyer, c'est le choc
- « Cinquante ouvertures. Pas une de plus. » : sec, détaché, deux phrases nettes
- « Zéro. » : un seul mot, plat, sans triomphe. Laisser 1 s de silence après
- « Tout tient à une seule boucle. » : ralentir, poser chaque mot
- « Le hasard n'a pas bougé. » : pause d'une demi-seconde. « C'est le chemin
  qui a changé. » : plus bas, plus lent, comme une conclusion

Pauses :
- 0,5 s après « de survivre »
- 1 s après « Zéro. »
- 2 s après « trente et un pour cent » (laisser le chiffre respirer)
- 0,5 s entre « Le hasard n'a pas bougé. » et « C'est le chemin qui a changé. »

À éviter : voix de présentateur télé, montée en pitch sur chaque phrase,
sourire audible. On veut quelqu'un qui a vérifié, pas quelqu'un qui vend.
```

---

## 6. À ne pas dire

- ❌ « le hasard n'existe pas » — faux, et démolissable en commentaire
- ❌ « les prisonniers sont plus intelligents » — ils ne le sont pas
- ❌ « c'est de la triche » — non, c'est autorisé par l'énoncé
- ❌ un chiffre non vérifié à l'écran — c'est toute la crédibilité de la chaîne

**La phrase qui reste** : *le hasard n'a pas bougé, c'est le chemin qui a changé.*
