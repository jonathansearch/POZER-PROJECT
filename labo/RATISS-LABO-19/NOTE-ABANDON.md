# NOTE D'ABANDON — cycle 19 : la mesure « nombre de sous-fonctions »

**Statut : `[ÉCHEC]` `[ABANDON]`.** Ce cycle ne produit aucun résultat utilisable, et la
raison est instructive. Il est conservé intégralement.

## Ce que je voulais

Après le cycle 18, le filtre était clair : il faut un invariant qui **ne s'effondre pas quand
la dimension croît**. J'ai donc cherché une mesure purement combinatoire — le nombre de
sous-fonctions d'une fonction booléenne — et j'ai annoncé dans le protocole :

```text
profondeur(f) ≥ ⌈log₂ #sub(f)⌉
```

## Ce que le calcul a montré : la mesure n'est pas canonique

Trois conventions raisonnables donnent **trois nombres différents** pour la même fonction
`AND₃` (profondeur exacte : `3`) :

| convention | `#sub(AND₃)` | `2^profondeur` | la borne tient ? |
|---|---|---|---|
| sous-cubes distincts (avec leur masque) | **15** | 8 | non |
| valeurs seules (arité respectée) | **8** | 8 | oui, de justesse |
| à renommage des variables près | **5** | 8 | oui |

Et le cas qui tue la borne dans **toutes** les conventions est le plus simple : la **fonction
constante**. Profondeur `0`, donc `2^0 = 1`, mais ses sous-fonctions sont les constantes sur
`1`, `2`, `4` variables : `4` objets distincts si l'on respecte l'arité, `1` si on ne la
respecte pas. Aucune convention ne donne `#sub ≤ 1`.

## La faute, et elle est dans ma tête, pas dans le code

J'ai attribué à cette mesure un théorème classique que je n'ai **pas vérifié** : « le nombre
de sous-fonctions minore la profondeur d'un arbre de décision ». C'est faux. Ce qui est vrai
(et que je ne démontre pas ici) concerne la **taille des formules**, pas la profondeur, et
je ne construirai pas sur un souvenir.

## Pourquoi cet abandon vaut mieux qu'un cycle réussi

1. **Une mesure doit être canonique avant de borner quoi que ce soit.** Trois conventions,
   trois nombres, aucune borne : sans canonicalité, il n'y a pas d'invariant.
2. **C'est exactement le piège des preuves naturelles, vécu de l'intérieur.** La mesure est
   facile à calculer, elle est « grande sur presque tout », et elle ne borne **rien**. La
   barrière de Razborov–Rudich n'est pas une abstraction : c'est ce qui vient de se passer.
3. **Le protocole a fait son travail.** Le lot A (deux algorithmes indépendants) a détecté
   l'incohérence en 40 millisecondes. Sans lui, j'aurais publié une borne fausse avec des
   tableaux propres.

## Ce qui est conservé

- `RESULTATS-ECHEC-01.txt` : la sortie du premier lancement, `318/832`, avec les 514 échecs.
- `PROTOCOLE.md` : la prédiction fausse, telle qu'elle a été gelée avant exécution.
- Les trois conventions testées, ci-dessus.

## Ce que je ne referai pas

Annoncer une borne avant d'avoir vérifié **la définition** de la mesure qui la porte.
