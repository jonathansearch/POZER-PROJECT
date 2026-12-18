# Protocole v2 — cycle 14 : bug d'instrument dans la fonction de Möbius

`RESULTATS-ECHEC-01.txt` : **1 211/1 253**, 42 échecs, **tous dans le lot A3** (la formule
close). Les lots A1, A2, A4 et A5 passent : le graphe libre est connexe, le graphe restreint
a exactement `1 + #{pgcd > 1}` composantes, tout état de pgcd > 1 est isolé, et les états de
pgcd 1 forment bien **une seule** composante (la conjecture A5 tient pour `N = 3..60`).

## La faute

```python
def mu(n):
    m, p, k = n, 2, 0
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0: return 0
            k += 1
        p += 1
    return -1 if k % 2 else 1        # <- le facteur premier restant n'est jamais compté
```

Pour `n = 2` la boucle ne tourne pas (`4 > 2`) et la fonction rend `+1` au lieu de `−1`.
`μ` était donc fausse pour **tout** nombre dont le plus grand facteur premier dépasse la
racine carrée — c'est-à-dire presque tous. Le résultat : `f_primitives` comptait mal, et la
formule A3 tombait pour tout `N` non trivial.

Correction : après la boucle, si `m > 1`, il reste un facteur premier, donc `k += 1`.

## Ce qui ne change pas

Les 1 253 contrôles, les prédictions, les lots. Seule l'implémentation de `μ` est corrigée.
L'échec est conservé : il documente que la formule close a d'abord été mise en défaut par
son propre instrument, pas par les mathématiques.
