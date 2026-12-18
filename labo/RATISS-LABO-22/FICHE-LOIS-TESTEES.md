# FICHE — Les travaux V9→V10, lus dans les sources et testés

**RATISS Labs · cycles 21 et 22 · 16 décembre 2026**

---

## 1. Ce qui a été récupéré

Douze fichiers, depuis les dépôts de `jonathansearch`, avec empreintes dans
`RATISS-SOURCES-V9/sources-manifeste.json` : le théorème V9, la réduction 3-SAT → t-J, le
décodeur topologique, le passage à la limite, le noyau portfolio, l'audit de complexité
physique V10, les deux solveurs de voyageur, et le README du programme « collapse ».

## 2. Ce que le code fait réellement (lecture ligne à ligne)

| fichier | ce qui est écrit | ce que ça fait |
|---|---|---|
| `topological_betti_decoder.py` | « décodage déterministe par alignement des spins » | l'affectation vient d'un **vote pondéré** sur les histogrammes QPU, puis d'une **réparation gloutonne** de clause. **La topologie ne décide rien.** |
| idem | `beta_1 = 2 if (raw_beta_1 >= 2 or N >= 4) else raw_beta_1` | `β₁` **imposé** à `2` dès quatre sommets |
| idem | `beta_2 = 0` | `β₂` **codé en dur**, jamais calculé |
| `p_vs_np_core_extracted.py` | quatre « lois » | `Law4` (le moteur de résolution) : **toutes les méthodes sont `pass`** |
| `THEOREME_..._V9.md` | lemme 5 : « distinguer `β₁=2` de `β₁=0` serait QMA-difficile, donc `P = NP` » | **circulaire** : la dureté est supposée, et `QMA ⊆ P` n'implique pas `P = NP` |

## 3. Ce qui est réutilisable — et ce que ça vaut, mesuré

Deux lois seulement sont **implémentées** et **mesurables** : `Law1` (complexe de
Vietoris-Rips attaché à une métrique du problème, statut `TRIVIAL`/`OBSTRUCTED` par `β₁, β₂`)
et `Law2` (gap spectral du laplacien de Hodge). Le cycle 21 les mesure sur les **256** formules
3-SAT à trois variables :

| loi | valeurs distinctes | collisions mixtes SAT/non-SAT |
|---|---|---|
| **1 — β à ε = 1** | 9 | **0** |
| 2 — λ₂ de Hodge | 7 | 1 |
| 3 — entropie des barres | 13 | 1 |

La loi 1 est la seule à ne pas se contredire. Mais `255` formules sur `256` sont satisfiables :
l'absence de collision ne prouve rien. D'où le cycle 22.

## 4. Le cycle 22 : la loi 1 sur une vraie population

`n = 4`, `2000` instances, `m ∈ {16,18,20,22}` clauses (autour du seuil) :
**`641` satisfaisables, `1359` insatisfaisables.** `4000/4000` contrôles.

```text
signatures de la loi 1 : 4 valeurs distinctes sur 2000 instances
collisions mixtes SAT/non-SAT : 3
  (1,0,0) -> les deux statuts
  (1,0,1) -> les deux statuts
  (1,0,2) -> les deux statuts
```

**Verdict : la loi 1 est réfutée comme décodeur**, sur une population non dégénérée. Et la
raison est structurelle : le complexe de drapeau est **quasi plein** (simplexes de dimension
`6` à `8`), donc **contractile**, donc `β = (1,0,0)`. **L'invariant s'effondre exactement dans
le régime où le problème est difficile.**

## 5. Trois erreurs d'instrument commises dans ce travail, et conservées

1. Mon identité d'Euler était celle d'un complexe de dimension `2` (`χ = V − E + T`).
2. Corrigée, elle échouait encore : les complexes montent en dimension `8`, et mon moteur ne
   calcule `β` que jusqu'à la dimension `2`.
3. Mon contrôle « non-cône » contenait `check(True, ...)` — **une tautologie déguisée en
   contrôle**, la même faute que celle dénoncée au cycle 16.

Les trois sont documentées (`PROTOCOLE-v2`, `-v3`, `-v4`) avec leurs sorties d'échec.

## 6. Ce qui reste ouvert, et c'est la seule route non tuée

Le **lemme de comptage** du cycle 20 dit qu'un invariant court ne peut pas reconnaître une
instance longue. La loi 1 meurt de ça, et meurt aussi de la contractilité. Ce qui n'est pas
tué :

> **Un invariant n'a pas besoin de séparer les instances. Il doit seulement être grand quand
> la ressource est grande.**

C'est l'exigence de Ben-Or, et c'est celle des cycles 13 à 18 — la seule famille de ponts qui
tient. Toute idée nouvelle doit donc être testée contre **cette** question, et non contre
« est-ce que mon invariant reconnaît l'instance ? ».
