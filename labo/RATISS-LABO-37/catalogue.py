#!/usr/bin/env python3
"""Cycle 37 (sortie B) : catalogue des formes d'espaces de solutions — botanique."""
import random
import sys
from itertools import product
from statistics import pstdev

count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def instance(n, m, rnd):
    return [tuple((v, rnd.choice([True, False])) for v in rnd.sample(range(n), 3))
            for _ in range(m)]


def solutions(cl, n):
    return [a for a in product([False, True], repeat=n)
            if all(any(a[v] == s for v, s in c) for c in cl)]


def grappes(sols, n):
    idx = {s: i for i, s in enumerate(sols)}
    par = list(range(len(sols)))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for i, s in enumerate(sols):
        for v in range(n):
            t = list(s)
            t[v] = not t[v]
            j = idx.get(tuple(t))
            if j is not None:
                a, b = find(i), find(j)
                if a != b:
                    par[a] = b
    tailles = {}
    for i in range(len(sols)):
        r = find(i)
        tailles[r] = tailles.get(r, 0) + 1
    return len(tailles), max(tailles.values())


def signature(sols, n):
    W, plus = grappes(sols, n)
    ds = [sum(1 for a, b in zip(sols[i], sols[j]) if a != b)
          for i in range(len(sols)) for j in range(i + 1, len(sols))]
    diam = max(ds) if ds else 0
    bb = sum(1 for v in range(n) if len({s[v] for s in sols}) == 1) / n
    return {
        'grappes': W,
        'plus_grande': round(plus / len(sols), 2),
        'diametre': diam,
        'gel': round(bb, 2),
        'taille': round(len(sols).bit_length() - 1, 0),
        'etalement': round(pstdev(ds), 1) if len(ds) > 1 else 0.0,
    }


def main():
    rnd = random.Random(20261216)
    formes = {}
    total = 0
    for n in range(10, 15):
        for d in (3.0, 3.5):
            m = int(round(d * n))
            for _ in range(6):
                cl = instance(n, m, rnd)
                sols = solutions(cl, n)
                if len(sols) < 2:
                    continue
                sig = signature(sols, n)
                total += 1
                check(sig['grappes'] >= 1, f'A n={n} d={d}: grappes < 1')
                check(sig['grappes'] <= len(sols), f'B n={n} d={d}: grappes > solutions')
                check(sig['diametre'] <= n, f'C n={n} d={d}: diamètre > n')
                perm = list(range(n))
                rnd.shuffle(perm)
                cl2 = [tuple((perm[v], s) for v, s in c) for c in cl]
                sols2 = solutions(cl2, n)
                sig2 = signature(sols2, n)
                check(sig2 == sig, f'D n={n} d={d}: signature non invariante')
                cle = (sig['grappes'], sig['plus_grande'], sig['gel'], sig['taille'])
                formes[cle] = formes.get(cle, 0) + 1

    print(f'{total} espaces de solutions décrits ; {len(formes)} formes distinctes\n')
    print('grappes | plus grande | gel  | taille | fréquence')
    print('--------+-------------+------+--------+----------')
    for cle in sorted(formes, key=lambda c: (-formes[c], c)):
        g, pg, gel, t = cle
        print(f'{g:7d} | {pg:11.2f} | {gel:4.2f} | {int(t):6d} | {formes[cle]:3d}')

    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    for f in failures[:6]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
