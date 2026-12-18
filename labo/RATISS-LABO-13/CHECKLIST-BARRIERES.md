# CHECKLIST DES BARRIÈRES — le test à faire passer à toute idée de borne inférieure

**RATISS Labs · cycle 13 · 16 décembre 2026**

But : éviter de perdre des mois sur une idée morte. Trois questions, dans cet ordre. Une
idée qui échoue à une seule est à abandonner **telle quelle** (elle peut survivre dans un
modèle restreint — voir plus bas).

---

## Question 1 — L'idée relativise-t-elle ?

**Le test.** Donne à ton algorithme une boîte noire magique qui répond « oui/non » à
n'importe quelle question en un pas. Si ta preuve fonctionne encore dans ce monde, elle est
**relativisante**, donc invalide pour séparer P et NP.

**Pourquoi.** Baker–Gill–Solovay (1975) : il existe des mondes avec boîte noire où P = NP et
d'autres où P ≠ NP. Une preuve qui marche dans *tous* les mondes prouverait une chose fausse
dans l'un d'eux. C'est une impossibilité, pas une opinion.

**Ce qui passe.** Une preuve qui utilise une propriété **concrète** du calcul (la structure
d'un circuit, le codage des entrées), impossible à donner à une boîte noire.

## Question 2 — L'idée est-elle une « preuve naturelle » ?

**Le test.** Ton invariant est-il (a) **constructible** (calculable en temps polynomial sur
la table de vérité) et (b) **grand sur presque toutes les fonctions** ? Si oui, elle est
« naturelle ».

**Pourquoi.** Razborov–Rudich (1994) : une preuve naturelle ne peut pas séparer P de NP,
parce qu'elle marcherait aussi contre des générateurs pseudo-aléatoires dont l'existence est
admise par tous. C'est le mur qui a tué la génération de bornes inférieures des années 1980.

**Ce qui passe.** Un invariant **difficile à calculer** (non constructible), ou qui n'est
pas grand sur presque tout, ou qui dépend d'une propriété fine de la fonction visée.

## Question 3 — L'idée s'algébrise-t-elle ?

**Le test.** Ta preuve survit-elle si on remplace les algorithmes par des algorithmes
« algébriques » (polynômes à la place de circuits) ? Si oui, elle tombe sous
Aaronson–Wigderson (2008) : même problème, version algébrique.

**Ce qui passe.** Une preuve qui utilise une propriété **non algébrisable** — typiquement un
argument de comptage ou de structure discrète qui n'a pas d'analogue polynomial.

---

## Le verdict pour le pont Ben-Or (cycle 13)

| question | verdict | pourquoi |
|---|---|---|
| relativisation | **passe** | le modèle (arbre de décision linéaire) n'a pas de notion de boîte noire ; la preuve compte des feuilles |
| preuves naturelles | **passe** | l'invariant `W` porte sur un **ensemble** `S`, pas sur une fonction booléenne en `n` variables ; il n'est pas « grand sur presque tout » |
| algébrisation | **passe** | l'argument est un comptage de composantes connexes, sans analogue polynomial |

**Pourquoi Ben-Or échappe aux trois :** il ne parle pas de circuits. Il change le **modèle**.
C'est la seule famille de résultats de borne inférieure qui tient depuis 40 ans : arbres de
décision, profondeur, communication, requêtes, monotonie.

> **Règle à retenir :** *on ne bat pas P vs NP en réécrivant l'énoncé ; on le bat (peut-être)
> en trouvant un modèle restreint où un invariant force une borne, puis en élargissant le
> modèle jusqu'à ce que ça casse — et en étudiant exactement où ça casse.*

---

## Mode d'emploi pour une idée neuve

```text
1. Écris l'énoncé en une phrase : « si INVARIANT > f(n) alors RESSOURCE > g(n) ».
2. Vérifie que INVARIANT est calculable exactement sur des familles (sinon ce n'est pas un invariant).
3. Passe les 3 questions ci-dessus. Échec sur une seule → change de modèle, pas de notation.
4. Cherche un contre-exemple numérique : une famille où l'invariant est grand mais la ressource petite.
   (C'est le test le plus rapide : il tue 90 % des idées en une heure.)
5. Seulement ensuite, cherche la preuve.
```

Le point 4 est celui que le langage RATISS sait faire mieux que la main : calcul exact,
familles systématiques, et un échec conservé vaut un résultat.
