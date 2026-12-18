# Protocole v2 — cycle 22 : deux fautes, dont une dans le contrôle

`RESULTATS-ECHEC-01.txt` : **2114/4000**, 1886 échecs, tous sur le lot A.

## Faute 1 — le contrôle d'Euler était faux

J'ai écrit `χ = |sommets| − |arêtes| + |triangles|`. C'est l'identité d'Euler pour un complexe
de **dimension 2**. Or le complexe de drapeau peut avoir des **3-simplexes** (quatre clauses
mutuellement adjacentes). La bonne formule est

```text
χ = Σ_k (−1)^k · #{simplexes de dimension k}     sur TOUTES les dimensions présentes
```

## Faute 2 — la population était dégénérée

`2000` instances, **`1` seule insatisfiable**. J'ai tiré `m ∈ {7,8,9}` clauses parmi `32`,
alors que le seuil de satisfiabilité pour 3-SAT à `n = 4` est autour de `m ≈ 17`. J'ai donc
testé la loi 1 sur une population où l'insatisfiabilité n'existe pratiquement pas — le
contraire de ce que le protocole annonçait.

Correction : `m ∈ {16, 18, 20, 22}`, au-dessus et autour du seuil, pour obtenir une vraie
proportion des deux statuts.

## Ce qui ne change pas

Les `4000` contrôles, les deux lots, la cible. Seuls la formule du contrôle et la plage de
`m` changent. L'échec est conservé : il documente que **le contrôle était plus faux que le
résultat**.
