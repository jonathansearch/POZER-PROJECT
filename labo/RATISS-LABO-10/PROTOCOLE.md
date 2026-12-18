# Protocole préfixé — cycle 10 : le saut de l'indice à travers une arête

## Question (laissée ouverte par le protocole 08)

`Ind_γ(x)` est entier et vaut `1` dedans, `0` dehors pour un polygone simple. Traverser une
arête doit donc faire varier `Ind_γ` de `±1` : c'est là que le cycle « compte ». Le cycle 08
n'a pas testé ce saut, faute de point extérieur **garanti**. On le construit ici.

## Deux certificats exacts, au lieu d'un `ε` deviné

Soit `P` convexe, orienté positivement, et une arête `e = (a,b)`, `d = b − a`.

- **Point extérieur certifié.** `n_out = (d_y, −d_x)` pointe à droite de `d`, donc à
  l'extérieur. Pour `x_out = m + ε·n_out` (`m` milieu de l'arête, `ε > 0` quelconque) :
  `cross(a,b,x_out) = ε·cross(a,b,n_out) = −ε·|d|² < 0`. Or, pour un convexe orienté
  positivement, l'intérieur est le demi-plan `cross(a,b,·) > 0` : `x_out` est donc
  **strictement extérieur**, pour tout `ε > 0`, et le certificat ne dépend pas de `ε`.
- **Point intérieur certifié.** Soit `c` le centroïde des sommets, strictement intérieur
  par convexité, et `x_in = m + (c − m)/4`. Le segment ouvert `]m, c[` est dans l'intérieur
  par convexité : `x_in` est **strictement intérieur**.

On prend `ε = 1/4`. Aucun flottant, aucune tolérance : les deux points sont certifiés par
des inégalités rationnelles exactes.

## Lots fixés

- **Lot A — le saut, sur les 642 polygones convexes des cycles 08** (516 triangles de la
  grille `4×4`, 126 enveloppes convexes de la grille `3×3`). Pour chaque arête, `2` contrôles :
  1. certificats : `cross(a,b,x_out) < 0`, `cross(a,b,x_in) > 0`, ni l'un ni l'autre sur le bord ;
  2. saut : `Ind(x_in) = 1`, `Ind(x_out) = 0`, donc `Ind(x_in) − Ind(x_out) = +1`.
  Nombre d'arêtes : `516×3 + (56×3 + 70×4) = 1 548 + 448 = 1 996`. Soit `3 992` contrôles.
- **Lot B — polygone non convexe, 56 cas.** Les quadruplets de `{0,1,2}²` non en position
  convexe (126 − 70) : un point `p` est strictement dans le triangle des trois autres. On
  forme le polygone simple `h0, h1, p, h2`. `4` contrôles par cas :
  1. `Aire^± > 0` (orientation positive conservée par insertion d'un point intérieur) ;
  2. `Ind = 1` au centroïde de **chaque** triangle de l'éventail (l'éventail d'un polygone
     simple pave le polygone, donc ces points sont strictement intérieurs) ;
  3. `Ind = 0` en un point hors de la boîte englobante (l'indice est nul sur la composante
     non bornée) ;
  4. `Ind` égale l'oracle de parité sur les points de grille hors courbe.
  Soit `4×56 = 224`.
- **Lot C — trois algorithmes indépendants.** Pour chaque polygone (642 convexes + 56 non
  convexes), un contrôle global : l'indice calculé par **rayon horizontal**, par **rayon
  vertical** (rotation exacte de `−90°` puis même algorithme) et par **parité** coïncident
  sur tous les points de grille hors courbe. Soit `698`.

## Cible, commande, ressources

- Total fixé : `3 992 + 224 + 698 = 4 914`. Cible **4 914/4 914**, 0 échec, calcul exact.
- Commande : `python RATISS-LABO-10/saut_indice.py`, CPU, < 120 s.
- Protocole et script hachés avant exécution ; sorties et échecs conservés.

## Question suivante tirée du protocole

Le saut vaut `+1` pour une arête franchie de l'extérieur vers l'intérieur. La somme des
sauts le long d'un chemin fermé qui ne traverse pas la courbe doit donc être nulle : c'est
la version discrète de « l'indice est localement constant ». Testable au cycle suivant en
construisant des chemins rationnels et en comptant les traversées.
