# FICHE — Le rivage recule ; l'exposant, non

**RATISS Labs · cycle 34 · 16 décembre 2026**

---

## 1. Ce qu'on mesure enfin : la position, pas la couche

Les cycles 25 à 33 ont établi que la difficulté est une **position** dans une famille, pas une
propriété d'une couche. Alors on mesure **la position elle-même** : où est le bord, et comment
se déplace-t-il quand la couche grandit ?

Bissection sur `δ` pour trouver `δ_bord(n)` où le taux de satisfiabilité vaut `0,5` (`100` couches
par point), `n = 8..20`.

## 2. Le rivage recule — et c'est net

| `n` | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|
| `δ_bord` | **5,256** | 4,869 | 4,729 | 4,799 | 4,658 | 4,693 | **4,717** |

**Recul : `0,54`** — dix fois l'erreur d'échantillonnage (`±0,05`). Ce n'est pas du bruit.

> **Le bord n'est pas un point fixe : il recule quand la couche grandit.**

C'est la confirmation quantitative de ce que le cycle 25 avait vu qualitativement, et c'est la
preuve que la « position » est un objet réel, pas une façon de parler.

## 3. L'exposant, lui, n'est pas identifiable

J'ai ajusté `δ_bord(n) = δ∞ + b·n^(−θ)`. Le résultat est **dégénéré** :

```text
δ_bord(n) = 4,690 + 18 412 · n^(−5,00)
```

`θ = 5,00` est **la borne** de mon balayage, et `b = 18 412` est absurde. Un ajustement qui fuit
vers la borne ne mesure rien : il dit seulement **« l'exposant est au moins 5 »**, ce qui n'est pas
une mesure.

**Ce n'est pas une faute de calcul. C'est une limite de résolution :** avec `n ≤ 20`, sept points,
et une erreur de `±0,05` par point, une loi de puissance à trois paramètres n'est pas déterminable.

## 4. Ce qu'il faudrait, et c'est chiffrable

| exigence | pourquoi |
|---|---|
| `n ≥ 50` | la loi de puissance n'a de sens qu'au-delà du régime de petite taille |
| `≥ 1 000` couches par point | pour descendre l'erreur sous `0,015` |
| un estimateur exact du taux | énumération pour `n ≤ 20`, sinon échantillonnage de solutions |

Autrement dit : **la question est bonne, l'instrument est trop petit.**

## 5. Ce qui reste vrai, et ce qui ne l'est pas

| affirmation | statut |
|---|---|
| le bord recule avec `n` | **`[CALCUL]`** — `0,54` de recul, dix fois le bruit |
| le bord suit une loi de puissance | **`[HYPOTHÈSE]`** — l'ajustement est dégénéré |
| l'exposant vaut 2 (ou 2/3, ou 5) | **`[NON MESURÉ]`** — aucune valeur n'est identifiée |
| `δ∞ ≈ 4,69` | **`[NON FIABLE]`** — conséquence de l'ajustement dégénéré |

## 6. Les deux fautes d'instrument, gardées

1. **Revérifier avec un tirage neuf** : j'ai exigé une inégalité stricte entre deux échantillons
   bruités de `100` couches. Corrigé en `400` couches et tolérance `2,4 σ`.
2. **Exiger la monotonie pas à pas** : la suite remonte de `0,04` entre `n = 12` et `n = 14`, ce
   qui est du bruit. La bonne phrase est une **tendance**. C'est la **deuxième fois** que je fais
   cette faute (cycle 24). Notée comme récidive.

## 7. La phrase

> **Le rivage recule : c'est mesuré. De combien par unité de taille : ce n'est pas mesuré. Le
> programme sait maintenant exactement de quel instrument il a besoin — et ce n'est pas de plus
> d'idées, c'est de plus de taille.**
