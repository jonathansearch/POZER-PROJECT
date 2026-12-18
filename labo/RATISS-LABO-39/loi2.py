#!/usr/bin/env python3
"""Cycle 39 : la loi 2 (gap de Hodge) sur une vraie population. Dernier reste du dossier V9."""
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


def instance(n, m, rnd):
    return [tuple((v, rnd.choice([True, False])) for v in rnd.sample(range(n), 3))
            for _ in range(m)]


def satisfiable(cl, n, limite=20000):
    cpt = [0]

    def simplifie(c, v, val):
        out = []
        for d in c:
            if any(x == v and t == val for x, t in d):
                continue
            nd = tuple((x, t) for x, t in d if not (x == v and t != val))
            if not nd:
                return None
            out.append(nd)
        return out

    def rec(c):
        cpt[0] += 1
        if cpt[0] > limite:
            return None
        if not c:
            return True
        for d in c:
            if len(d) == 1:
                v, val = d[0]
                sub = simplifie(c, v, val)
                if sub is None:
                    return False
                return rec(sub)
        freq = {}
        for d in c:
            for v, _ in d:
                freq[v] = freq.get(v, 0) + 1
        v = max(freq, key=freq.get)
        for val in (True, False):
            sub = simplifie(c, v, val)
            if sub is not None and rec(sub):
                return True
        return False

    r = rec(cl)
    return False if r is None else r


def lambda2(cl, n):
    """Gap de Hodge de dimension 0 : connectivite algebrique du graphe de co-occurrence."""
    adj = [[0] * n for _ in range(n)]
    for c in cl:
        vs = [v for v, _ in c]
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                adj[vs[i]][vs[j]] = 1
                adj[vs[j]][vs[i]] = 1
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        L[i][i] = float(sum(adj[i]))
        for j in range(n):
            if i != j:
                L[i][j] = -float(adj[i][j])
    sp = jacobi(L)
    return sp[1] if len(sp) > 1 else 0.0


def jacobi(a, tol=1e-13, itermax=800):
    n = len(a)
    m = [row[:] for row in a]
    for _ in range(itermax):
        p, q, mx = 0, 1, 0.0
        for i in range(n):
            for j in range(i + 1, n):
                if abs(m[i][j]) > mx:
                    mx, p, q = abs(m[i][j]), i, j
        if mx < tol:
            break
        theta = (m[q][q] - m[p][p]) / (2 * m[p][q])
        t = (1 if theta >= 0 else -1) / (abs(theta) + (theta * theta + 1) ** 0.5)
        c = 1 / (t * t + 1) ** 0.5
        s = t * c
        for k in range(n):
            mkp, mkq = m[k][p], m[k][q]
            m[k][p] = c * mkp - s * mkq
            m[k][q] = s * mkp + c * mkq
        for k in range(n):
            mpk, mqk = m[p][k], m[q][k]
            m[p][k] = c * mpk - s * mqk
            m[q][k] = s * mpk + c * mqk
    return sorted(m[i][i] for i in range(n))


def main():
    rnd = random.Random(20261216)
    n, m, N = 4, 18, 2000
    valeurs = {}
    sat_count = 0
    for _ in range(N):
        cl = instance(n, m, rnd)
        s = satisfiable(cl, n)
        l2 = lambda2(cl, n)
        check(l2 >= -1e-9, f'A: lambda2 negatif ({l2})')
        check(l2 <= n + 1e-9, f'B: lambda2 > n ({l2})')
        # invariance par permutation
        perm = list(range(n))
        rnd.shuffle(perm)
        cl2 = [tuple((perm[v], t) for v, t in c) for c in cl]
        check(abs(lambda2(cl2, n) - l2) < 1e-4, 'C: lambda2 non invariant')
        sat_count += s
        cle = round(l2, 6)
        valeurs.setdefault(cle, set()).add(s)
    distinctes = len(valeurs)
    mixtes = sum(1 for s in valeurs.values() if len(s) == 2)
    part_min = min(sat_count, N - sat_count) / N
    check(part_min >= 0.20,
          f'D: population degeneree ({sat_count}/{N} calmables, classe minoritaire {part_min:.1%})')
    print(f'{N} couches a n={n}, m={m} : {sat_count} calmables, {N - sat_count} impossibles')
    print(f'classe minoritaire : {part_min:.1%} (exige >= 20%)')
    print(f'valeurs distinctes de lambda2 (a 1e-6) : {distinctes}')
    print(f'collisions mixtes (meme valeur, statut different) : {mixtes}')
    print()
    if mixtes == 0:
        print('VERDICT : la loi 2 SURVIT sur cette population (0 collision mixte).')
        print('          Elle merite donc une campagne dediee, pas un abandon.')
    else:
        print(f'VERDICT : la loi 2 est REFUTEE ({mixtes} collisions mixtes).')
    print(f'\nBILAN : {count - len(failures)}/{count} controles reussis ; {len(failures)} echec(s).')
    for f in failures[:5]:
        print('ECHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
