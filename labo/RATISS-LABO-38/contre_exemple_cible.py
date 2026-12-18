#!/usr/bin/env python3
"""Cycle 38 (sortie A bis) : chercher un contre-exemple au pont, en ciblant les feuilles
déconnectées. Hyperplans structurés pour maximiser les feuilles en morceaux."""
import random
import sys
from itertools import product

count = 0
failures = []
pires = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def hyperplan(n, rnd, mode):
    if mode == 'diff':
        i, j = rnd.sample(range(n), 2)
        w = [0] * n
        w[i], w[j] = rnd.choice([1, 2]), -rnd.choice([1, 2])
    elif mode == 'sum3':
        idx = rnd.sample(range(n), min(3, n))
        w = [0] * n
        for i in idx:
            w[i] = rnd.choice([-2, -1, 1, 2])
    else:
        w = [rnd.randint(-2, 2) for _ in range(n)]
    if all(c == 0 for c in w):
        w[0] = 1
    return tuple(w), rnd.choice([-2, -1, 0, 1, 2])


def arbre(n, prof, rnd, mode):
    if prof == 0:
        return ('f', rnd.choice([0, 1]))
    w, t = hyperplan(n, rnd, mode)
    return ('n', w, t, arbre(n, prof - 1, rnd, mode), arbre(n, prof - 1, rnd, mode))


def evalue(a, p):
    if a[0] == 'f':
        return a[1]
    _, w, t, g, d = a
    return evalue(g if sum(c * x for c, x in zip(w, p)) <= t else d, p)


def feuilles(a):
    return 1 if a[0] == 'f' else feuilles(a[3]) + feuilles(a[4])


def comps(S, n):
    if not S:
        return 0
    vus, c = set(), 0
    for p in S:
        if p in vus:
            continue
        c += 1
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
    return c


def main():
    rnd = random.Random(20261216)
    total = 0
    for n in (3, 4, 5, 6):
        for prof in (2, 3, 4):
            for mode in ('diff', 'sum3', 'rand'):
                for _ in range(1200):
                    a = arbre(n, prof, rnd, mode)
                    k = feuilles(a)
                    S = {p for p in product([0, 1], repeat=n) if evalue(a, p) == 1}
                    W = comps(S, n)
                    total += 1
                    check(W <= 2 ** k, f'A n={n}: W={W} > 2^k')
                    pires.append((W / k if k else 0, W, k, n, prof, mode))
                    if W > k:
                        failures.append(f'CONTRE-EXEMPLE n={n} prof={prof} mode={mode}: '
                                        f'W={W} > k={k}, S={sorted(S)}')
    pires.sort(reverse=True)
    print(f'{total} arbres testés (hyperplans structurés, feuilles déconnectées ciblées)')
    print('\nles dix pires rapports W/k :')
    for r, W, k, n, prof, mode in pires[:10]:
        print(f'  W/k = {r:.2f}  (W={W}, k={k}, n={n}, prof={prof}, {mode})')
    ce = [f for f in failures if f.startswith('CONTRE')]
    print(f'\nCONTRE-EXEMPLES au pont (W > k) : {len(ce)}')
    for f in ce[:3]:
        print(' ', f)
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')


if __name__ == '__main__':
    main()
