# FICHE — Les deux bords : impossibilité et viscosité

**RATISS Labs · cycle 26 · 16 décembre 2026**

---

## 1. Ce qu'on a mesuré

Un **transfert** = retourner la polarité d'un point = le pas d'une recherche locale.
Le **nombre de transferts pour calmer une couche** est son **temps de relaxation**.

Mesuré sur `n = 10..22`, `δ = 3,5..6,0`, `25` instances par point, en ne comptant que les
courses **qui aboutissent** (un temps de relaxation n'existe que si le système relaxe).

## 2. Le résultat : deux bords

| | bord d'**impossibilité** | bord de **viscosité** |
|---|---|---|
| où | `δ ≈ 4,45` | `δ ≈ 5,5` |
| ce qui s'y passe | plus aucune polarisation ne calme la couche | des couches **encore calmables** résistent longuement |
| comment on le voit | taux de satisfiabilité → 0 | pic du nombre de transferts |
| en physique | transition thermodynamique | transition **dynamique** (mode-coupling) |
| dans ta langue | la couche devient **impossible** | la couche devient **visqueuse** |

**Le pic des transferts n'est pas au bord d'impossibilité : il est au bord de viscosité**,
environ `1,0` plus loin. Et le noyau dur augmente avec la taille (`0,12` à `n = 10`, `0,45` à
`n = 20`) : la difficulté ne se dissout pas, elle se déplace.

## 3. L'analogie qui explique (et ce n'est pas une image)

Un **verre de spin** ne se fige pas quand il devient impossible : il se fige **avant**, dans un
état où les contraintes sont encore satisfaisables mais où le système ne trouve plus son chemin.
Deux températures : la dynamique (où il se bloque) et la thermodynamique (où l'ordre disparaît).
C'est exactement ce que la mesure montre ici : **deux épaisseurs**.

## 4. Ce que ça change dans ta langue

Avant ce cycle, « le centre » était **un point** où la couche basculait. La mesure dit autre
chose :

> **Le centre est une bande à deux bords. Le premier rend la couche impossible ; le second la
> rend visqueuse. Et la difficulté vit au second.**

C'est une correction de ta propre image, apportée par la mesure — et elle est plus utile que
l'image de départ, parce qu'elle dit **où** regarder : pas au bord du possible, mais au bord du
**fluide**.

## 5. Ce que ça donne à tester ensuite

1. **Le noyau dur comme invariant.** La fraction de couches calmables mais non calmées est un
   nombre qui **croît avec la taille** : c'est un candidat sérieux, et il mesure la **distance
   au bord de viscosité**, pas la taille.
2. **La demi-rotation contre la viscosité.** La propagation unitaire (ta demi-rotation) retire
   les points forcés : combien de transferts économise-t-elle au bord visqueux ?
3. **Le troisième bord.** Dans les verres, il y a souvent une troisième échelle (le plateau).
   À chercher : une épaisseur où le temps de relaxation **cesse de croître**.
