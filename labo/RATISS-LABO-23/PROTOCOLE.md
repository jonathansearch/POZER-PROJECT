# Protocole — cycle 23 : la parité, et la structure de croissance de son espace

## Le principe, et pourquoi il est transdisciplinaire

Le même argument apparaît partout : **dans un espace fini, le nombre d'objets de degré impair
est pair**. Conséquence : si tu en tiens un, il en existe un autre.

| discipline | l'invariant | l'objet impair |
|---|---|---|
| combinatoire | lemme des poignées de main | sommet de degré impair |
| théorie des jeux | théorème d'impair de Nash | équilibre de Nash (nombre impair, générique) |
| physique statistique | parité des états fondamentaux | configuration de bord |
| topologie | bord d'une variété | point de bord |
| algorithmique | `PPA` / `PPAD` | « deuxième extrémité » d'un chemin |

## La question de croissance — et c'est la vraie question

Le principe garantit **l'existence**, pas le **coût de la trouver**. Et le coût dépend d'une
seule chose : **la taille de l'espace dans lequel l'invariant vit**, comparée à la taille de la
**description** de l'instance.

Deux régimes, mesurés ici :

- **Espace explicite** (`PPA`) : le graphe est donné, taille `n`. La marche coûte `n − 1` :
  **linéaire**.
- **Espace succinct** (`PPAD`) : le graphe est décrit par un **petit programme** de `n` bits,
  mais il a `2ⁿ` sommets. La marche coûte `2ⁿ − 1` : **exponentielle**, pour une description
  **linéaire**.

C'est la structure de croissance demandée : le même invariant, la même garantie, et un coût
qui passe de linéaire à exponentiel **par le seul fait de la compression de la description**.

## Lots

- **A1** (29) : instance explicite en chemin `1—2—…—n` ; la marche depuis `1` atteint `n` en
  exactement `n − 1` pas, pour `n = 2..30`.
- **A2** (29) : le nombre de sommets de degré impair vaut `2` (l'invariant lui-même).
- **A3** (29) : sous une relabellisation aléatoire (graine fixée), la longueur de marche est
  inchangée : `n − 1`. L'invariant ne dépend pas des noms.
- **B1** (21) : instance succincte `succ(i) = i + 1` sur `2ⁿ` sommets ; la marche depuis `0`
  coûte `2ⁿ − 1`, pour `n = 2..22`.
- **B2** (21) : la description tient en `64 + n` bits — donc **linéaire** en `n`.
- **C1** (1) : le rapport `longueur / description` croît exponentiellement pour `B` et reste
  borné pour `A` ; à `n = 20`, le rapport de `B` dépasse `1000 ×` celui de `A`.

## Cible, commande

- Total : `87 + 42 + 1 = 130`. Cible **130/130**, 0 échec, calcul exact.
- Commande : `python RATISS-LABO-23/parite_croissance.py`, CPU, < 120 s.
