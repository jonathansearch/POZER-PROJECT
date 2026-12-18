# Protocole préfixé — cycle 14 : ce que les transferts distinguent exactement

## D'où vient ce cycle

Jonathan a transmis un document de vision (`RATISS-VISION-ROTATIONNELLE-JONATHAN.docx`) :
un triangle `T` à trois valeurs, des **transferts** (une valeur passe de A à B, la somme ne
change pas), des **demi-rotations** (2,2,2 → 1,1,1 avec un reste au centre), des couches
d'hyper-triangles, et un voyageur à quatre villes. Ce cycle transforme cette vision en
objets calculables, et **teste ce qu'elle distingue vraiment**.

Deux points du document sont des affirmations à vérifier, pas des résultats : « la somme est
conservée » (vrai, et le document le dit déjà) et « le contour de 76 donne 45 » (à tester).

## La question mathématique exacte

Sur le triangle `T`, un **état** est un triplet `(a,b,c) ∈ ℕ³`. Un **transfert unitaire** est

```text
(a,b,c) → (a−1, b+1, c)   si a ≥ 1        (et de même pour toute paire de sommets)
```

On construit le **graphe des transferts** `Transf(N)` : sommets = les compositions de `N` en
trois parts, arêtes = les transferts unitaires. `β₀` est le nombre de composantes connexes,
calculé exactement (rang sur `F₂` de la matrice d'incidence, moteur du cycle 07).

Deux graphes sont comparés :

- `Transf(N)` **libre** : tous les transferts unitaires.
- `Transf_g(N)` **restreint** : seuls les transferts qui **préservent le pgcd**.

## Ce que le cycle prédit avant exécution (et pourquoi)

**A1 — le graphe libre est connexe : `β₀ = 1`.** `[DÉMONSTRATION]` On relie toute composition
à `(N,0,0)` en déplaçant les unités une par une ; le graphe est donc connexe. Conséquence
pour la vision : **les transferts seuls ne distinguent rien d'autre que la somme**.

**A2 — le graphe restreint : `β₀ = 1 + #{états de pgcd > 1}`.** `[DÉMONSTRATION]` Si
`g = pgcd(a,b,c) > 1`, alors `g | a` et `g | b` ; un transfert préserve le pgcd seulement si
`a ≡ 1 (mod g)` et `b ≡ −1 (mod g)`, ce qui est impossible puisque `g ≥ 2` divise `a` et `b`.
**Donc tout état de pgcd > 1 est isolé.** Les états de pgcd 1 restent à relier entre eux —
c'est la conjecture A5.

**A3 — formule close.** `[CALCUL]` Avec `f(m) = #{compositions de m de pgcd 1}`
`= Σ_{e|m} μ(e)·C(m/e+2, 2)` (inversion de Möbius),

```text
β₀(Transf_g(N)) = 1 + Σ_{d|N, d≥2} f(N/d)
```

**A5 — conjecture** : les états de pgcd 1 forment **une seule** composante. C'est la seule
partie non démontrée ; si elle est fausse, la sortie le dira et la formule A3 tombera avec.

## Lots fixés

- **A1** : `β₀(Transf(N)) = 1` pour `N = 3..40`. `38` contrôles.
- **A2** : `β₀(Transf_g(N)) = 1 + #{pgcd > 1}` pour `N = 3..60`. `58` contrôles.
- **A3** : la formule de Möbius pour `N = 3..60`. `58` contrôles.
- **A4** : tout état de pgcd > 1 est **isolé** (degré 0) pour `N = 3..30`. `28` contrôles.
- **A5** : les états de pgcd 1 forment une seule composante pour `N = 3..60`. `58` contrôles.

### Lot B — la demi-rotation, formalisée (951 contrôles)

La demi-rotation du document est une **division par 2 avec reste au centre** :

```text
Demi(a,b,c) = (⌊a/2⌋, ⌊b/2⌋, ⌊c/2⌋)      centre C = (a mod 2) + (b mod 2) + (c mod 2)
```

Identité exacte : `Σ après = (Σ avant − C)/2`. Deux demi-rotations :
`Σ après 2 = (Σ avant − C₁ − 2C₂)/4`. Et en itérant jusqu'à `(0,0,0)` :

```text
N = Σ_k 2^{k−1} · C_k          (les centres successifs sont les chiffres binaires de N)
```

- **B1** : identité de la demi-rotation pour les `455` triplets de somme ≤ 12.
- **B2** : identité binaire `N = Σ 2^{k−1} C_k` pour `N = 1..40`. `40` contrôles.
- **B3** : l'exemple du document, `2,2,2 → 1,1,1` avec centre `0`. `1` contrôle.
- **B4** : composition de deux demi-rotations pour les `455` triplets de somme ≤ 12.

### Lot C — le voyageur à quatre villes, exact (6 contrôles)

Les trois circuits possibles de `K₄` sont énumérés et chiffrés exactement.

- **C1–C4** : instance 1 (côtés `19`, diagonales `1`) : contour `76`, meilleur `40` ;
  instance 2 (côtés `19`, diagonales `30`) : contour `76`, meilleur `76`.
- **C5** : la recette du document (`76 − 45 = 31`, `31 − 1 = 30`, `6×30/4 = 45`) est
  arithmétiquement juste **et donne 45 pour les deux instances**, dont les optima sont
  `40` et `76` : elle est donc **aveugle à l'instance**. C'est la réfutation propre.
- **C6** : les trois circuits sont distincts et énumérés.

### Lot D — parité et « deuxième bout » (56 contrôles)

Lemme des poignées de main : le nombre de sommets de degré impair est pair.
- **D1** : sur `Transf(N)`, `N = 3..30` : ce nombre est pair. `28` contrôles.
- **D2** : depuis chaque sommet impair, la marche déterministe (« prendre le voisin de plus
  petit indice ») aboutit à **un autre** sommet impair — c'est l'argument de PPA, exercé.
  `28` contrôles. **Ce n'est pas une preuve d'appartenance à PPA** : il faudrait une
  réduction et un graphe décrit de façon compacte.

## Cible, commande, ressources

- Total : `240 + 951 + 6 + 56 = 1 253`. Cible **1 253/1 253**, 0 échec, calcul exact.
- Commande : `python RATISS-LABO-14/transferts.py`. CPU, < 180 s.
- Aucun moteur modifié : `rank_f2` du cycle 07 est importé tel quel.

## Ce qui n'est pas dans ce cycle, et pourquoi

Les « couches d'hyper-triangles », la « déconstruction » et le « centre de coordination » ne
sont pas formalisés ici : leur sens dépend d'une décision de Jonathan (que fait A, B, C ?).
Le cycle les laisse explicitement `[OUVERT]` plutôt que d'inventer une définition.
