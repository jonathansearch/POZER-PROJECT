#!/usr/bin/env python3
"""Cycle 31 : invariants non locaux — connectivité, grappes, étalement des recouvrements."""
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


def laplacien_lambda2(cl, n):
    adj = [[0] * n for _ in range(n)]
    for c in cl:
        vs = [v for v, _ in c]
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                adj[vs[i]][vs[j]] = 1
                adj[vs[j]][vs[i]] = 1
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        d = sum(adj[i])
        L[i][i] = float(d)
        for j in range(n):
            if i != j:
                L[i][j] = -float(adj[i][j])
    return jacobi(L)


def jacobi(a, tol=1e-12, itermax=300):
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
            t = tuple(t)
            if t in idx:
                a, b = find(i), find(idx[t])
                if a != b:
                    par[a] = b
    groupes = {}
    for i in range(len(sols)):
        groupes.setdefault(find(i), 0)
        groupes[find(i)] += 1
    tailles = sorted(groupes.values(), reverse=True)
    return len(tailles), tailles[0]


def distances(sols, n):
    ds = []
    for i in range(len(sols)):
        for j in range(i + 1, len(sols)):
            ds.append(sum(1 for a, b in zip(sols[i], sols[j]) if a != b))
    return ds


def backbone(sols, n):
    return sum(1 for v in range(n) if len({s[v] for s in sols}) == 1) / n


def course(cl, n, rnd, max_flips, affect):
    occ = {v: [k for k, c in enumerate(cl) if any(x == v for x, _ in c)] for v in range(n)}

    def sats(k):
        return any(affect[x] == t for x, t in cl[k])

    sat = [sats(k) for k in range(len(cl))]
    for f in range(max_flips):
        unsat = [k for k in range(len(cl)) if not sat[k]]
        if not unsat:
            return f
        k = rnd.choice(unsat)
        v = rnd.choice(cl[k])[0] if rnd.random() < 0.3 else cl[k][0][0]
        affect[v] = not affect[v]
        for j in occ[v]:
            sat[j] = sats(j)
    return None


def rang(xs):
    ordre = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(ordre):
        j = i
        while j + 1 < len(ordre) and xs[ordre[j + 1]] == xs[ordre[i]]:
            j += 1
        for k2 in range(i, j + 1):
            r[ordre[k2]] = (i + j) / 2
        i = j + 1
    return r


def spearman(xs, ys):
    if len(xs) < 5:
        return 0.0
    rx, ry = rang(xs), rang(ys)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    dx = sum((a - mx) ** 2 for a in rx) ** 0.5
    dy = sum((b - my) ** 2 for b in ry) ** 0.5
    return num / (dx * dy) if dx and dy else 0.0


def main():
    rnd = random.Random(424242)
    densites = [2.5, 3.0, 3.5]
    noms = ['lam2', 'grappes', 'plus_grande', 'etalement', 'vide', 'backbone']
    cellules = {}
    for n in range(10, 15):
        for d in densites:
            m = int(round(d * n))
            vals = {k: [] for k in noms}
            t1s, t2s = [], []
            for _ in range(10):
                cl = instance(n, m, rnd)
                sols = solutions(cl, n)
                if len(sols) < 3:
                    continue
                sp = laplacien_lambda2(cl, n)
                lam2 = sp[1] if len(sp) > 1 else 0.0
                g, plus = grappes(sols, n)
                ds = distances(sols, n)
                valeurs = {
                    'lam2': lam2 / n,
                    'grappes': g / len(sols),
                    'plus_grande': plus / len(sols),
                    'etalement': (pstdev(ds) / n) if len(ds) > 1 else 0.0,
                    'vide': ((max(ds) - min(ds)) / n) if ds else 0.0,
                    'backbone': backbone(sols, n),
                }
                for nom in noms:
                    vals[nom].append(valeurs[nom])
                check(0 <= lam2 <= n + 1e-9, f'B n={n} d={d}: λ₂ hors bornes')
                check(1 <= g <= len(sols), f'C n={n} d={d}: grappes hors bornes')
                perm = list(range(n))
                rnd.shuffle(perm)
                cl2 = [tuple((perm[v], s) for v, s in c) for c in cl]
                sp2 = laplacien_lambda2(cl2, n)
                sols2 = solutions(cl2, n)
                g2, plus2 = grappes(sols2, n)
                check(abs((sp2[1] if len(sp2) > 1 else 0.0) - lam2) < 1e-6
                      and g2 == g and plus2 == plus,
                      f'A n={n} d={d}: invariant non invariant')
                t1 = course(cl, n, rnd, 10 * n, [rnd.choice([False, True]) for _ in range(n)])
                dep = list(sols[0])
                for v in rnd.sample(range(n), max(1, n // 5)):
                    dep[v] = not dep[v]
                t2 = course(cl, n, rnd, 10 * n, dep)
                if t1 is not None and t2 is not None:
                    t1s.append(t1)
                    t2s.append(t2)
            if len(t1s) >= 4:
                cellules[(n, d)] = {nom: (spearman(vals[nom], t1s), spearman(vals[nom], t2s))
                                    for nom in noms}

    print('invariant     | accord + | accord de signe | verdict')
    survivants = []
    for nom in noms:
        accords = sum(1 for c in cellules.values() if c[nom][0] > 0.05 and c[nom][1] > 0.05)
        signes = sum(1 for c in cellules.values()
                     if (c[nom][0] > 0.05 and c[nom][1] > 0.05)
                     or (c[nom][0] < -0.05 and c[nom][1] < -0.05))
        if signes >= (len(cellules) + 1) // 2:
            survivants.append(nom)
        print(f'{nom:13s} | {accords:2d} / {len(cellules):2d} | {signes:2d} / {len(cellules):2d}'
              f' | {"SURVIT" if nom in survivants else "tombé"}')
    print('\ndétail (T1/T2) :')
    for (n, d), c in sorted(cellules.items()):
        print(f'  n={n:2d} δ={d:3.1f} : ' +
              '  '.join(f'{nom}={c[nom][0]:+.2f}/{c[nom][1]:+.2f}' for nom in noms))
    print(f'\nSURVIVANTS : {survivants if survivants else "aucun"}')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    for f in failures[:8]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
