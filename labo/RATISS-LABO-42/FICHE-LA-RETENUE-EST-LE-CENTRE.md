# FICHE — La retenue est le centre

**RATISS Labs · cycle 42 · 16 décembre 2026**

---

## 1. Ce qu'on a fait, et pourquoi si petit

Jonathan : *« on va aller petit à petit sur des cas très concrets avec des nombres »*.

Alors on a pris **47 et 83**. On les a multipliés. On a regardé **ce que la multiplication fait**,
puis on l'a refaite avec les objets de la langue : **rotation**, **axes**, **centre `𝟙`**.

Pas de grande échelle. Pas de revendication. Un cas, puis des tailles qui montent doucement
jusqu'à **512 chiffres**, pour voir la forme de la croissance.

---

## 2. Trois multiplications, le même résultat

| taille | école | Karatsuba | **rotation** | rotation (s) | identiques |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 0,000 | oui |
| 8 | 64 | 45 | 64 | 0,000 | oui |
| 64 | 4 096 | 1 057 | 4 096 | 0,000 | oui |
| 256 | 65 536 | 9 695 | 65 536 | 0,008 | oui |
| 512 | 262 144 | 28 249 | 262 144 | **0,036** | oui |

**Les trois donnent le même produit, à toutes les tailles.** La rotation est exacte.

**Mais il faut le dire nettement :** la rotation **ne fait pas moins** de multiplications que
l'école. Elle fait **les mêmes** (n²), rangées autrement. **Karatsuba est le seul qui gagne**
(n^1,585).

> **La rotation ne gagne pas en vitesse. Elle gagne en structure.** Les axes sont
> **indépendants** : on peut les calculer en parallèle. Ce n'est pas un détail — c'est
> exactement ce qu'on va chercher pour le retournement.

---

## 3. La rotation, en détail — 47 × 83

La table des produits, poids faible en premier :

```text
        b0=3  b1=8
  a0=7    21    56
  a1=4    12    32
```

**On la fait tourner de 45°** : les anti-diagonales deviennent les **axes**.

```text
axe 0 : 21        = 21
axe 1 : 56 + 12   = 68
axe 2 : 32        = 32
```

**Et la valeur est conservée :**

```text
21·1 + 68·10 + 32·100 = 3901 = 47 × 83
```

C'est le **transfert** de la langue, exactement : on range autrement, on ne crée rien. Vérifié par
assertion **à chaque appel**.

---

## 4. 🎯 Le centre `𝟙` — la question ouverte est tranchée

Jonathan, dans `langue/README.md` :

> *« Le symbole `𝟙` est le nom du centre : cela ne veut pas dire qu'il est le nombre `1` […]
> il reste à expliquer pourquoi cette association serait valable ailleurs, **et comment le centre
> intervient concrètement dans le calcul**. »*

**Voici la réponse. Le centre `𝟙`, c'est la retenue.**

```text
axe 0 :  21 + 0 =  21  ->  chiffre 1,  retenue 2  ->  𝟙
axe 1 :  68 + 2 =  70  ->  chiffre 0,  retenue 7  ->  𝟙
axe 2 :  32 + 7 =  39  ->  chiffre 9,  retenue 3  ->  𝟙
axe 3 :   0 + 3 =   3  ->  chiffre 3,  retenue 0
                                              résultat : 3901
```

**Ce qui dépasse 9 ne peut pas rester dans l'axe.** Ce n'est pas une erreur d'arrondi : c'est
**le reste de la division par 10**, et il **change d'axe**.

Trois choses deviennent vraies d'un coup :

| ce que Jonathan disait | ce que le calcul montre |
|---|---|
| « le reste, qui ne se distribue pas » | la retenue **ne se distribue pas** dans son axe : elle **passe** au suivant |
| « il reste à expliquer pourquoi le reste y est associé » | ici, `𝟙` **est** le reste de `÷ 10`. L'association n'est pas une coïncidence |
| « comment il intervient concrètement » | **sans `𝟙`, les axes ne donnent aucun chiffre.** Il n'est pas décoratif : il fait le résultat |

**`𝟙` n'est pas le nombre 1** — Jonathan avait raison de le dire. **`𝟙` est ce qui déborde.** Et
« ce qui déborde » vaut `2`, `7` ou `3` selon l'axe.

---

## 5. Le retournement — et où la barrière est exactement

On connaît le produit. On veut retrouver les axes.

```text
produit : 3901
dernier chiffre : 1
donc axe 0 ≡ 1 (mod 10)
axe 0 peut valoir : 1, 11, 21, 31, 41, ...
```

**Déjà ambigu.** La retenue a mangé l'information. Et même avec les axes exacts, il faudrait
retrouver la table — plusieurs tables donnent les mêmes axes, parce que la somme mélange les
produits.

**Deux effacements successifs :**

```text
table  --(somme par axe)-->  axes  --(retenue)-->  chiffres
  ^                            ^                      ^
  |                            |                      |
on perd les produits      on perd le débordement   ce qu'on a
```

---

## 6. 🧭 La philosophie du retournement

C'est la question que Jonathan a posée : *« ça ne sert à rien de vouloir attaquer en gros si on ne
comprend pas la philosophie du retournement NP. »*

**Voici ce que ce petit cas apprend, et c'est précis :**

> **Le retournement NP n'est pas un problème de vitesse. C'est un problème d'information.**
>
> Une rotation va dans un sens en temps polynomial. Elle est **irréversible non pas parce qu'elle
> est lente à inverser, mais parce qu'elle a effacé ce qu'il faudrait pour inverser.**
>
> Dans la multiplication, l'effacement est **localisé** : c'est le centre `𝟙`, à chaque axe.
> **La barrière n'est pas partout. Elle est à un endroit nommé.**

**D'où la direction de travail, et elle est concrète :**

| on a essayé | résultat |
|---|---|
| accélérer la rotation | inutile : elle est déjà polynomiale, et ça ne rend pas l'inverse possible |
| **chercher une rotation qui n'efface pas** | **c'est là qu'il faut chercher** |

**Pour contourner la barrière, il ne faut pas aller plus vite. Il faut une rotation sans perte** —
une représentation où l'on peut revenir aux axes **sans rien avoir mangé**. Tant qu'on tourne avec
une retenue, on perd. C'est ça, la philosophie du retournement.

---

## 7. Ce qui n'est pas prouvé

- **Ce n'est pas une méthode de factorisation.** On n'a rien cassé.
- **La rotation est `O(n²)`**, comme l'école. Aucun gain asymptotique n'est revendiqué.
- **« Le retournement est difficile » n'est pas démontré ici.** On a montré **où l'information
  est perdue** dans *cette* rotation. Une autre rotation pourrait ne rien perdre — c'est
  précisément la question ouverte.
- **512 chiffres, c'est la moyenne échelle.** On n'est pas allé plus loin, comme demandé.

---

## 8. Ce qu'on fait ensuite

1. **Chercher une rotation sans perte** sur un cas encore plus petit (2 chiffres × 2 chiffres),
   et voir s'il en existe une.
2. **Comparer les rotations** : laquelle efface le moins ? Sur quel critère ?
3. **Ne pas monter en taille** tant que la question 1 n'a pas de réponse.

> *« Il faut qu'on arrive d'abord à contourner certaines barrières. »* — On sait maintenant
> **laquelle** : l'effacement au centre `𝟙`.
