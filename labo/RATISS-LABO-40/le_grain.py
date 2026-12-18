#!/usr/bin/env python3
"""Cycle 40 (sortie B bis) : le grain. Y a-t-il des especes a d'autres tailles/epaisseurs ?"""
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
    gel = sum(1 for v in range(n) if len({s[v] for s in sols}) == 1) / n
    return (W, round(plus / len(sols), 2), round(gel, 2),
            max(ds) if ds else 0, round(pstdev(ds), 1) if len(ds) > 1 else 0.0)


def main():
    rnd = random.Random(20261216)
    cellules = {}
    for n in (8, 10, 12, 14, 16):
        for d in (2.0, 2.5, 3.0, 3.5):
            m = int(round(d * n))
            formes = {}
            total = 0
            for _ in range(25):
                cl = instance(n, m, rnd)
                sols = solutions(cl, n)
                if len(sols) < 2:
                    continue
                sig = signature(sols, n)
                total += 1
                check(sig[0] >= 1 and sig[0] <= len(sols), f'A n={n} d={d}')
                check(sig[3] <= n, f'B n={n} d={d}')
                formes[sig] = formes.get(sig, 0) + 1
            if total:
                cellules[(n, d)] = (total, len(formes), formes)

    print('n  | delta | objets | formes | freq>=3 | freq=1')
    print('---+-------+--------+--------+---------+-------')
    tot_obj = tot_form = tot_esp = 0
    for (n, d) in sorted(cellules):
        total, nf, formes = cellules[(n, d)]
        esp = sum(1 for v in formes.values() if v >= 3)
        seuls = sum(1 for v in formes.values() if v == 1)
        tot_obj += total
        tot_form += nf
        tot_esp += esp
        print(f'{n:2d} | {d:5.1f} | {total:6d} | {nf:6d} | {esp:7d} | {seuls:5d}')
    print(f'\nTOTAL : {tot_obj} objets, {tot_form} formes, {tot_esp} formes vues >= 3 fois')
    check(tot_obj > 0, 'C: aucun objet')
    print(f'\nBILAN : {count - len(failures)}/{count} controles reussis ; {len(failures)} echec(s).')
    for f in failures[:5]:
        print('ECHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
