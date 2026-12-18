#!/usr/bin/env python3
"""Cycle 41 : la vraie borne de W en fonction de k et de n. Le pont W <= 2^k tient-il en grand ?"""
import random
import sys
from itertools import product

count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def hyperplan(n, rnd):
    mode = rnd.choice(['diff', 'sum3', 'rand'])
    if mode == 'diff':
        i, j = rnd.sample(range(n), 2)
        w = [0] * n
        w[i], w[j] = rnd.choice([1, 2]), -rnd.choice([1, 2])
    elif mode == 'sum3':
        idx = rnd.sample(range(n), 3)
        w = [0] * n
        for i in idx:
            w[i] = rnd.choice([-2, -1, 1, 2])
    else:
        w = [rnd.randint(-2, 2) for _ in range(n)]
    if all(c == 0 for c in w):
        w[0] = 1
    return tuple(w), rnd.choice([-2, -1, 0, 1, 2])


def arbre(n, prof, rnd):
    if prof == 0:
        return ('f', rnd.choice([0, 1]))
    w, t = hyperplan(n, rnd)
    return ('n', w, t, arbre(n, prof - 1, rnd), arbre(n, prof - 1, rnd))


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
    print('n  | prof | k  | 2^k  | W max | W/k max | W/2^k max | contre-ex. W>2^k')
    print('---+------+----+------+-------+---------+-----------+------------------')
    for n in (5, 6, 7, 8, 9):
        for prof in (2, 3):
            k = 2 ** prof
            Wmax = 0
            rk = 0.0
            r2 = 0.0
            ce = 0
            for _ in range(1500):
                a = arbre(n, prof, rnd)
                S = {p for p in product([0, 1], repeat=n) if evalue(a, p) == 1}
                W = comps(S, n)
                check(W <= 2 ** k, f'A n={n} prof={prof}: W={W} > 2^k')
                if W > 2 ** k:
                    ce += 1
                Wmax = max(Wmax, W)
                rk = max(rk, W / k)
                r2 = max(r2, W / 2 ** k)
            print(f'{n:2d} | {prof:4d} | {k:2d} | {2**k:4d} | {Wmax:5d} | {rk:7.2f} | {r2:9.3f} | {ce:16d}')
    print(f'\nBILAN : {count - len(failures)}/{count} controles reussis ; {len(failures)} echec(s).')
    for f in failures[:5]:
        print('ECHEC:', f)


if __name__ == '__main__':
    main()
