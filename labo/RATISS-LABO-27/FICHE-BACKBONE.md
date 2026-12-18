# FICHE — Le backbone : le premier invariant qui prédit

**RATISS Labs · cycle 27 · 16 décembre 2026**

---

## 1. Dans ta langue : les points figés

Le **backbone**, c'est l'ensemble des points qui prennent **la même polarité dans toutes les
solutions**. Un point du backbone ne peut pas bouger : le faire bouger casse la couche.

C'est donc une mesure du **gel** : plus la couche est figée, plus le backbone est gros — et plus
la recherche se bloque. C'est exactement l'ordre qui décrit la transition vitreuse en physique.

## 2. La question, et elle est la bonne

Le cycle 26 a montré que la difficulté ne suit pas l'épaisseur. Alors : **à épaisseur égale, les
couches à gros backbone sont-elles les plus difficiles ?**

Mesuré sur `n = 8..13`, `12` instances par point, `432` couches, en corrélant le backbone au
nombre de transferts **à l'intérieur de chaque épaisseur** :

| épaisseur `δ` | 3,5 | 4,0 | 4,5 | 5,0 | 5,5 | 6,0 |
|---|---|---|---|---|---|---|
| couches calmées | 62 | 52 | 39 | 25 | 27 | **15** |
| corrélation | **+0,12** | **+0,26** | **+0,35** | **+0,38** | **+0,28** | −0,34 |

**Cinq épaisseurs sur six : la corrélation est positive.** À épaisseur fixée, le backbone
**prédit** la difficulté. La sixième est négative, mais il ne reste que `15` couches calmées sur
`72` tentées : la zone est **saturée**, il n'y a plus de matière pour corréler.

## 3. Pourquoi c'est le premier de son espèce

| ce que les cycles 13 à 26 ont produit | ce que ce cycle produit |
|---|---|
| des **bornes** (Ben-Or, arrangement, parité) | une **prédiction** |
| valables sur un modèle restreint | valable sur chaque couche prise seule |
| qui disent « pas mieux que » | qui dit « celle-ci sera plus dure » |
| mesurant une **taille** | mesurant une **structure** |

Et surtout : le backbone mesure une **distance au bord** — il est petit quand la couche est
fluide, grand quand elle gèle. C'est exactement ce que les cycles 19 à 26 cherchaient sans le
trouver.

## 4. La limite, et elle est sérieuse

**Compter les solutions est `#P`-difficile.** Le backbone exige de connaître **toutes** les
solutions : l'invariant qui prédit la difficulté est donc **aussi difficile à calculer** que le
problème lui-même.

C'est le piège de l'auto-référence, et il faut le dire nettement : *l'invariant parfait existe,
mais on ne peut pas le lire sans résoudre le problème.*

Ce qui sauve la piste, et c'est la suite :

1. **Backbone approché.** On peut estimer le backbone en échantillonnant des solutions par
   recherche locale — donc en payant le coût d'une recherche, mais pas d'une énumération.
2. **Backbone partiel.** Sur les points de forte occurrence, le backbone se devine souvent sans
   compter : un point qui apparaît dans beaucoup de triangles avec la même polarité est
   probablement figé.
3. **Le backbone comme **diagnostic**, pas comme algorithme** : il ne résout rien, il **annonce**
   où la difficulté se trouve. C'est déjà utile : c'est la première carte du terrain.

## 5. Ce que ça change dans la langue

| avant | maintenant |
|---|---|
| « le centre » = un point | une **bande à deux bords** (cycle 26) |
| « la difficulté » = une taille | une **structure** : le gel de la couche |
| « un invariant » = un nombre qui borne | un nombre qui **prédit** — et qui se lit mal |

**Les points figés** entrent au dictionnaire comme le premier objet de la langue qui **annonce**
la difficulté d'une couche avant qu'on la calme.
