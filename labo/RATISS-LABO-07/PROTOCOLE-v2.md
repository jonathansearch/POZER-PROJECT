# Protocole v2 — cycle 07 : drapeau, persistance, et correction de deux attentes

## Pourquoi une v2 (les échecs sont conservés)

`RESULTATS-ECHEC-01.txt` garde la sortie du premier lancement : **3 589/3 598 contrôles**,
9 échecs. L'analyse des échecs donne trois enseignements, dont deux erreurs de ma part.

1. **Convention de tri (échec cosmétique, 6 contrôles).** J'avais écrit les codes-barres H₀
   avec `(0,∞)` en tête ; le programme trie `(0,0)` avant `(0,∞)` car `0 < ∞`. Aucune
   mathématique là-dedans : je fixe le tri canonique.
2. **Erreur de calcul à la main n° 1 — `carré+diag1`.** J'avais prédit `H₁=[(0,1)]` ;
   la machine a donné `[(0,1), (1,1)]`. Elle a raison : au seuil 1, la diagonale crée
   **simultanément** un cycle et deux triangles ; le cycle naît et meurt à la même valeur.
   Il faut donc une barre `[1,1)`.
3. **Erreur de calcul à la main n° 2 — `pentagone+corde2`.** J'avais prédit `β₁=[1,1,0]` ;
   la machine a donné `[1,1,1]`. Elle a raison : la corde `(0,2)` remplit le triangle
   `0-1-2` mais laisse le 4-cycle `0-2-3-4-0` **non rempli** (il manque les arêtes `03`
   et `24`). Une corde dans un pentagone ne tue pas la classe ; elle la déplace.

**Conséquence de vocabulaire, importante pour le langage.** Les barres de longueur zéro
ne sont pas des invariants : elles correspondent à des classes qui naissent et meurent à
la même valeur, donc à des sommandes nuls du module de persistance, et leur nombre dépend
de l'ordre de départage des simplexes de même valeur. Seul le code-barres **de longueur
strictement positive** (plus les barres infinies) est un invariant de la filtration.

```text
Barres_k^{>0}(K^•)   partie invariante : barres [b,d) avec d>b ou d=∞
Barres_k^{=0}(K^•)   barres [b,b) : artefacts de départage, à déclarer, jamais comptées
β_k(t) = #{ [b,d) ∈ Barres_k^{>0} : b ≤ t < d }
```

La règle « rejeter les barres de durée zéro » du cycle 06 n'était donc pas une commodité
d'affichage : c'était déjà la bonne définition. Le cycle 07 la démontre par l'échec.

## Modèle (inchangé)

Graphe simple pondéré `(V,E,w_V,w_E)` ; complexe de drapeau = cliques ; naissance d'un
simplexe = maximum des poids de ses sommets et de ses arêtes ; `K_t` = simplexes de
naissance ≤ `t` ; réduction standard des matrices de bord sur `F₂` ; degrés 0 à 3.

## Cas fixés à la main (v2)

Seuils `t ∈ {0,1,2}`. On ne fixe que la partie invariante `Barres^{>0}` et les `β_k`.

| cas | données | H₀^{>0} | H₁^{>0} | β₀ | β₁ |
|---|---|---|---|---|---|
| 1 `carré` | `w_V=0`, 4-cycle de poids 0 | `[(0,∞)]` | `[(0,∞)]` | `[1,1,1]` | `[1,1,1]` |
| 2 `carré+diag1` | + diagonale `(0,2)` de poids 1 | `[(0,∞)]` | `[(0,1)]` | `[1,1,1]` | `[1,0,0]` |
| 3 `pentagone+corde2` | 5-cycle poids 0 + corde `(0,2)` poids 2 | `[(0,∞)]` | `[(0,∞)]` | `[1,1,1]` | `[1,1,1]` |
| 4 `deux carrés reliés` | 2 carrés + chemin `(3,4)`, poids 0 | `[(0,∞)]` | `[(0,∞),(0,∞)]` | `[1,1,1]` | `[2,2,2]` |
| 5 `triangle` | 3-cycle de poids 0 (drapeau remplit la face) | `[(0,∞)]` | `[]` | `[1,1,1]` | `[0,0,0]` |
| 6 `K4` | 6 arêtes de poids 0 (drapeau = 3-simplex) | `[(0,∞)]` | `[]` | `[1,1,1]` | `[0,0,0]` |
| 7 `carré+2diag2` | 4-cycle poids 0 + diagonales `(0,2),(1,3)` poids 2 | `[(0,∞)]` | `[(0,2)]` | `[1,1,1]` | `[1,1,0]` |

Le cas 7 est ajouté pour obtenir une mort **réelle** de classe : au seuil 2 le graphe
devient `K₄`, dont le drapeau est le 3-simplex plein, donc `β₁=0`.

Contrôles par cas, fixés avant exécution :
1. `Barres_0^{>0}` égale à la table ;
2. `Barres_1^{>0}` égale à la table ;
3. même code-barres positif avec un **départage inversé** des simplexes de même
   `(naissance, dimension)` — test d'invariance ;
4. pour chaque `t ∈ {0,1,2}` : `β₀` des barres contre parcours BFS indépendant ;
5. pour chaque `t` : `β₁` des barres contre `rang` calculé séparément ;
6. pour chaque `t` : identité d'Euler `Σ(−1)^k β_k = Σ(−1)^k n_k`.

Soit `12` contrôles par cas et `7×12 = 84`.

## Lots systématiques (inchangés)

- **Lot B** : 64 graphes étiquetés sur 4 sommets, `w_V=0`, arêtes présentes de poids 1.
  Par graphe : `β₀(0)=4` et `β₁(0)=0` ; `β₀(1)` contre BFS ; `β₁(1)` contre
  `m−n+c−rang(∂₂)` ; `β₁(1)` contre le rang direct ; Euler ; `∂∂=0` ; invariance sous
  la permutation `[2,0,3,1]`. Soit `7×64 = 448`.
- **Lot C** : 1 024 graphes sur 5 sommets, poids nuls. `β₀` contre BFS ; `β₁` contre
  `m−n+c−rang(∂₂)` ; Euler. Soit `3×1 024 = 3 072`.

## Cible et commande

- Total fixé : `84 + 448 + 3 072 = 3 604`. Cible **3 604/3 604**, 0 échec.
- Commande : `python RATISS-LABO-07/persistance_drapeau.py`, CPU, < 120 s.
- Le nombre de barres nulles est **imprimé** mais jamais contrôlé : il dépend du départage.
- Diagnostics hors bilan : nombre total de classes H₁ tuées par le remplissage sur le lot B,
  nombre de graphes du lot B contenant un triangle.
