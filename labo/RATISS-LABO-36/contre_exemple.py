#!/usr/bin/env python3
"""Cycle 36 : le pont « W ≤ 2^k » est-il vrai ? Recherche de contre-exemple."""
import random
import sys
from itertools import product

count = 0
failures = []
contre_exemples = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def arbre_aleatoire(n, profondeur, rnd):
    """Arbre binaire complet de profondeur d ; feuilles étiquetées 0/1 au hasard."""
    noeuds = []

    def construit(prof):
        if prof == 0:
            return ('feuille', rnd.choice([0, 1]))
        coeffs = tuple(rnd.randint(-3, 3) for _ in range(n))
        if all(c == 0 for c in coeffs):
            coeffs = tuple([1] + [0] * (n - 1))
        gauche = construit(prof - 1)
        droite = construit(prof - 1)
        return ('noeud', coeffs, gauche, droite)

    return construit(profondeur)


def evalue(arbre, point):
    if arbre[0] == 'feuille':
        return arbre[1]
    _, coeffs, g, d = arbre
    valeur = sum(c * x for c, x in zip(coeffs, point))
    return evalue(g if valeur <= 0 else d, point)


def feuilles(arbre):
    if arbre[0] == 'feuille':
        return 1
    return feuilles(arbre[2]) + feuilles(arbre[3])


def composantes(S, n):
    if not S:
        return 0
    vus = set()
    comp = 0
    for p in S:
        if p in vus:
            continue
        comp += 1
        pile = [p]
        vus.add(p)
        while pile:
            q = pile.pop()
            for i in range(n):
                r = list(q)
                r[i] = 1 - r[i]
                r = tuple(r)
                if r in S and r not in vus:
                    vus.add(r)
                    pile.append(r)
    return comp


def main():
    rnd = random.Random(20261216)
    pire_2k = 0.0
    pire_k = 0.0
    for n in (3, 4, 5):
        for prof in (1, 2, 3, 4):
            for _ in range(200):
                arbre = arbre_aleatoire(n, prof, rnd)
                k = feuilles(arbre)
                S = {p for p in product([0, 1], repeat=n) if evalue(arbre, p) == 1}
                W = composantes(S, n)
                check(W <= 2 ** k, f'A n={n} prof={prof}: W={W} > 2^k={2**k}')
                check(W <= k, f'B n={n} prof={prof}: W={W} > k={k}')
                if 2 ** k:
                    pire_2k = max(pire_2k, W / 2 ** k)
                pire_k = max(pire_k, W / k if k else 0)
                if W > 2 ** k and len(contre_exemples) < 3:
                    contre_exemples.append((n, prof, k, W, arbre, sorted(S)))
    print(f'pire rapport W / 2^k : {pire_2k:.3f}')
    print(f'pire rapport W / k   : {pire_k:.3f}')
    if contre_exemples:
        print(f'\nCONTRE-EXEMPLES trouvés : {len(contre_exemples)}')
        for n, prof, k, W, arbre, S in contre_exemples:
            print(f'  n={n} prof={prof} : k={k} feuilles, W={W} composantes')
            print(f'    S = {S}')
    else:
        print('\naucun contre-exemple à « W ≤ 2^k » sur 2400 arbres')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    for f in failures[:8]:
        print('ÉCHEC:', f)


if __name__ == '__main__':
    main()
