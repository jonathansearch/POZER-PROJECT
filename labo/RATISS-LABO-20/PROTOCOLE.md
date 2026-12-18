# Protocole — cycle 20 : la logique du décodeur topologique (V9), testée exactement

## D'où vient ce cycle

La carte `CARTE-TRAVAUX-P-VS-NP.md` décrit sept travaux de Jonathan sur `P vs NP`. Elle est
honnête : elle signale que le décodeur de `RATISS V9` **force** `β₁ = 2` dès qu'il y a quatre
sommets, que la réduction 3-SAT → t-J fait une recherche exhaustive puis ajoute une pénalité
qui dépend du résultat, et que le passage à la limite fixe des constantes.

Mais il y a une **logique réutilisable** dans V9 : *décoder la difficulté d'une instance à
partir d'un invariant topologique*. Ce cycle la reprend telle quelle, la reconstruit sur le
moteur exact du cycle 07 (aucune valeur forcée), et la **teste** sur toutes les instances dont
la réponse est connue.

## Le dispositif

Variables `x₁, x₂, x₃`. Les `2³ = 8` clauses possibles (trois variables distinctes, un signe
par variable). Les formules sont les `2⁸ = 256` sous-ensembles de ces clauses. La
satisfiabilité est calculée exactement (énumération des `8` affectations).

Deux complexes attachés à une formule, tous deux **canoniques** :

- `K₁` : graphe des **littéraux** (`6` sommets), arête si deux littéraux cohabitent dans une
  clause ; complexe de drapeau.
- `K₂` : graphe des **variables** (`3` sommets), arête si une clause contient les deux.

Deux invariants comparés :

- la **signature de Betti** `(β₀,β₁,β₂)` de `K₁` et `K₂` — c'est ce que le décodeur utilise ;
- le **code-barres** complet, avec la filtration `poids(arête) = plus petit indice de clause
  qui la crée`.

## La question testée

Un décodeur ne peut fonctionner que si la signature **sépare** les instances. On compte donc
les collisions : deux formules de même signature et de statut SAT différent.

## Lots

- **A** (256 contrôles) : la signature de Betti est invariante sous une permutation fixée des
  variables.
- **B** (256 contrôles) : le code-barres est cohérent avec les rangs à chaque seuil
  (`β_k(t)` des barres = `β_k` du complexe actif).
- **C** (256 contrôles) : la satisfiabilité est invariante par retournement de **tous** les
  signes (bijection évidente).
- **D** (3 contrôles) : `#signatures(Betti) < 256` ; `#signatures(code-barres) < 256` ; il
  existe une collision mixte SAT/non-SAT.

## Cible, commande

- Total : `768 + 3 = 771`. Cible **771/771**, 0 échec.
- Commande : `python RATISS-LABO-20/decodeur_v9.py`, CPU, < 60 s.

## Ce que le cycle doit produire

Le nombre de signatures distinctes, le nombre de collisions, et l'exemple explicite. Si une
collision mixte existe, **le décodeur ne peut pas fonctionner** — et la raison sera un
argument de **comptage**, donc sans dimension : c'est exactement ce que le cycle 18 réclamait.
