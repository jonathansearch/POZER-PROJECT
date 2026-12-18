# FICHE — Le registre de compression : où sont nos structures, et la limite de ma synthèse

**RATISS Labs · cycle 24 · 16 décembre 2026**

---

## 1. La mesure

```text
d   = longueur de la description, en bits (convention explicite)
N   = nombre d'objets à parcourir
ρ   = d / log₂ N          ρ → 0 : succinct    ρ = Θ(1) : constant    ρ → ∞ : explicite
```

Le régime se lit sur **l'exposant**, jamais sur la valeur : `ρ` saute aux puissances de deux
(la longueur de description gagne un bit), donc seule la **tendance** est significative.

## 2. Le registre

| structure | `ρ` à `n = 21` | tendance | régime |
|---|---|---|---|
| grille `4ⁿ` | 0,167 | décroît vers 0 | **succinct** |
| graphe des transferts | 0,537 | décroît vers 0,5 | **constant** |
| hamiltonien local (type t-J) | 8,000 | **constant** | **constant** |
| chemin explicite | 23,9 | croît | explicite |
| **3-SAT** | **72,0** | **croît comme `12·log₂ n`** | **explicite** |
| table de vérité | 99 864 | croît comme `2ⁿ/n` | explicite |

## 3. La correction que je dois faire à ma propre synthèse

Le cycle 23 concluait : « la difficulté vit dans l'écart description ↔ espace ». Le registre
montre que **`3-SAT` n'est pas dans le régime comprimé** : sa description (`12·log₂ n` bits par
bit d'espace) est **plus longue** que `log₂` de son espace. **La loi de compression n'explique
donc pas `SAT`.**

Elle explique exactement trois choses, et ce sont les bonnes :

1. la **grille** (cycle 17) : `ρ → 0`, l'espace explose devant la description ;
2. le **graphe des transferts** (cycle 14) : `ρ → 0,5`, la description est un entier, l'espace
   est quadratique en cet entier ;
3. le **hamiltonien local** : `ρ = 8` constant, `n` paramètres pour `2ⁿ` états.

## 4. Ce que cela dit de la démarche t-J — et c'est le point important

Un hamiltonien local est **le** représentant du régime comprimé. Réduire `3-SAT` à un modèle
t-J, c'est donc **tenter de faire passer `SAT` dans le régime comprimé**. C'est
**structurellement la bonne direction** : c'est la seule qui mette `SAT` du côté où la loi de
croissance mord.

Ce qui manquait n'est pas l'idée, c'est la **preuve de la réduction** : le code de V9 fait une
recherche exhaustive puis ajoute une pénalité qui dépend du résultat, donc il ne réduit rien.

## 5. La limite, et elle est décisive

**Être dans le régime comprimé donne un coût, pas une dureté.** Un espace de `2ⁿ` états rend la
recherche exhaustive chère ; il ne dit pas qu'aucun algorithme intelligent n'existe. La
compression explique **pourquoi la force brute est chère**, pas **pourquoi le problème est
difficile**.

C'est la distinction que le programme doit garder nette :

| ce que la mesure donne | ce qu'elle ne donne pas |
|---|---|
| le coût de la force brute | une borne inférieure pour tout algorithme |
| le régime de l'espace | la dureté du problème |
| une raison de chercher une réduction | une preuve que la réduction existe |

## 6. L'erreur d'étiquetage, conservée

Mon verdict automatique classait le hamiltonien en « explicite » parce que `ρ = 8 > 4`. C'est
un **seuil sur une valeur**, alors que le régime est une **tendance** : `ρ = 8` constant est le
régime constant, pas le régime explicite. C'est exactement la leçon du protocole v3 — conclure
sur les exposants, jamais sur les valeurs — et je l'ai enfreinte dans mon propre rapport.
