#!/usr/bin/env python3
"""Cycle 36b : le lemme clé — les points du cube dans un demi-espace sont-ils connexes ?"""
import random
import sys
from itertools import product

count = 0
failures = []
exemples = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def composantes(S, n):
    if not S:
        return 0
    vus, comp = set(), 0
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
    pire = 0
    for n in (3, 4, 5, 6):
        for _ in range(3000):
            w = tuple(rnd.randint(-4, 4) for _ in range(n))
            if all(c == 0 for c in w):
                continue
            seuil = rnd.randint(-3, 3)
            S = {p for p in product([0, 1], repeat=n)
                 if sum(a * b for a, b in zip(w, p)) <= seuil}
            W = composantes(S, n)
            check(W <= 1, f'D n={n}: demi-espace à {W} composantes, w={w}, seuil={seuil}')
            pire = max(pire, W)
            if W > 1 and len(exemples) < 3:
                exemples.append((n, w, seuil, sorted(S)))
    print(f'composantes maximales observées dans un demi-espace : {pire}')
    if exemples:
        print('\nDÉCONNEXIONS trouvées :')
        for n, w, s, S in exemples:
            print(f'  n={n} : {w}·x ≤ {s} donne {len(S)} points, non connexes : {S}')
    else:
        print('aucune : les points du cube dans un demi-espace sont TOUJOURS connexes')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    for f in failures[:5]:
        print('ÉCHEC:', f)


if __name__ == '__main__':
    main()
