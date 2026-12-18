#!/usr/bin/env python3
"""Cycle 32 : λ₂ (prédiction négative) et grappes (prédiction positive), deux graines."""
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


def simplifie(cl, v, val):
    out = []
    for d in cl:
        if any(x == v and t == val for x, t in d):
            continue
        nd = tuple((x, t) for x, t in d if not (x == v and t != val))
        if not nd:
            return None
        out.append(nd)
    return out


def solutions_toutes(cl, n):
    return [a for a in product([False, True], repeat=n)
            if all(any(a[v] == s for v, s in c) for c in cl)]


def solutions_limitees(cl, n, rnd, combien):
    out = []

    def rec(cl, affect):
        if len(out) >= combien:
            return
        if not cl:
            reste = [v for v in range(n) if v not in affect]
            a = dict(affect)
            for v in reste:
                a[v] = rnd.choice([False, True])
            out.append(tuple(a[v] for v in range(n)))
            return
        for c in cl:
            if len(c) == 1:
                v, val = c[0]
                sub = simplifie(cl, v, val)
                if sub is None:
                    return
                affect = dict(affect)
                affect[v] = val
                return rec(sub, affect)
        freq = {}
        for c in cl:
            for v, _ in c:
                freq[v] = freq.get(v, 0) + 1
        v = rnd.choice(list(freq))
        ordre = [True, False] if rnd.random() < 0.5 else [False, True]
        for val in ordre:
            sub = simplifie(cl, v, val)
            if sub is not None:
                a = dict(affect)
                a[v] = val
                rec(sub, a)

    rec(cl, {})
    return out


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
        L[i][i] = float(sum(adj[i]))
        for j in range(n):
            if i != j:
                L[i][j] = -float(adj[i][j])
    return jacobi(L)


def jacobi(a, tol=1e-14, itermax=1200):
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
            j = idx.get(tuple(t))
            if j is not None:
                a, b = find(i), find(j)
                if a != b:
                    par[a] = b
    return len({find(i) for i in range(len(sols))})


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


def passe(graine, partie, n_vals, densites, repetitions, combien_sols=None):
    rnd = random.Random(graine)
    cellules = {}
    for n in n_vals:
        for d in densites:
            m = int(round(d * n))
            lam2s, grappes_v, t1s, t2s = [], [], [], []
            for _ in range(repetitions):
                cl = instance(n, m, rnd)
                if combien_sols is None:
                    sols = solutions_toutes(cl, n)
                else:
                    sols = solutions_limitees(cl, n, rnd, combien_sols)
                if len(sols) < 3:
                    continue
                sp = laplacien_lambda2(cl, n)
                lam2 = sp[1] if len(sp) > 1 else 0.0
                g = grappes(sols, n)
                check(0 <= lam2 <= n + 1e-9, f'A1 n={n} d={d}: λ₂ hors bornes')
                check(1 <= g <= len(sols), f'B1 n={n} d={d}: grappes hors bornes')
                perm = list(range(n))
                rnd.shuffle(perm)
                cl2 = [tuple((perm[v], s) for v, s in c) for c in cl]
                sp2 = laplacien_lambda2(cl2, n)
                sols2 = (solutions_toutes(cl2, n) if combien_sols is None
                         else sols)
                l2b = sp2[1] if len(sp2) > 1 else 0.0
                check(abs(l2b - lam2) <= 1e-3 * max(1.0, abs(lam2)),
                      f'A2 n={n} d={d}: λ₂ non invariant')
                aretes = len({(min(v, w), max(v, w)) for c in cl
                              for i2, (v, _) in enumerate(c) for w, _ in c[i2 + 1:]})
                check(abs(sum(sp) - 2 * aretes) < 1e-6, f'A3 n={n} d={d}: trace spectrale')
                if combien_sols is None:
                    check(grappes(sols2, n) == g, f'B2 n={n} d={d}: grappes non invariantes')
                else:
                    check(grappes(sols, n) == g, f'B2 n={n} d={d}: grappes non invariantes')
                t1 = course(cl, n, rnd, 10 * n, [rnd.choice([False, True]) for _ in range(n)])
                dep = list(sols[0])
                for v in rnd.sample(range(n), max(1, n // 5)):
                    dep[v] = not dep[v]
                t2 = course(cl, n, rnd, 10 * n, dep)
                if t1 is not None and t2 is not None:
                    lam2s.append(lam2 / n)
                    grappes_v.append(g / len(sols))
                    t1s.append(t1)
                    t2s.append(t2)
            if len(t1s) >= 4:
                cellules[(n, d)] = {
                    'lam2': (spearman(lam2s, t1s), spearman(lam2s, t2s)),
                    'grappes': (spearman(grappes_v, t1s), spearman(grappes_v, t2s)),
                }
    return cellules


def bilan(cellules, nom, signe_voulu):
    ok = sum(1 for c in cellules.values()
             if (c[nom][0] * signe_voulu > 0.05 and c[nom][1] * signe_voulu > 0.05))
    return ok, len(cellules)


def main():
    print('=== Partie A : λ₂, prédiction NÉGATIVE ===')
    A = {}
    for graine in (20261216, 424242):
        A[graine] = passe(graine, 'A', range(10, 15), [2.5, 3.0, 3.5], 8)
        ok, tot = bilan(A[graine], 'lam2', -1)
        print(f'  graine {graine} : {ok}/{tot} cellules avec λ₂ négatif aux DEUX thermomètres')
        for (n, d), c in sorted(A[graine].items()):
            print(f'    n={n:2d} δ={d:3.1f} : λ₂={c["lam2"][0]:+.2f}/{c["lam2"][1]:+.2f}'
                  f'   grappes={c["grappes"][0]:+.2f}/{c["grappes"][1]:+.2f}')
    okA1, totA1 = bilan(A[20261216], 'lam2', -1)
    okA2, totA2 = bilan(A[424242], 'lam2', -1)
    seuil = 2 / 3
    check(okA1 >= seuil * totA1 and okA2 >= seuil * totA2,
          f'P1: λ₂ négatif {okA1}/{totA1} et {okA2}/{totA2} (seuil 2/3)')

    print('\n=== Partie B : grappes, prédiction POSITIVE, n = 16..20 ===')
    B = {}
    for graine in (20261216, 424242):
        B[graine] = passe(graine, 'B', range(16, 21), [2.5, 3.0], 6, combien_sols=5000)
        ok, tot = bilan(B[graine], 'grappes', +1)
        print(f'  graine {graine} : {ok}/{tot} cellules avec grappes positif aux DEUX thermomètres')
        for (n, d), c in sorted(B[graine].items()):
            print(f'    n={n:2d} δ={d:3.1f} : grappes={c["grappes"][0]:+.2f}/{c["grappes"][1]:+.2f}'
                  f'   λ₂={c["lam2"][0]:+.2f}/{c["lam2"][1]:+.2f}')
    okB1, totB1 = bilan(B[20261216], 'grappes', +1)
    okB2, totB2 = bilan(B[424242], 'grappes', +1)
    check(okB1 >= seuil * totB1 and okB2 >= seuil * totB2,
          f'P2: grappes positif {okB1}/{totB1} et {okB2}/{totB2} (seuil 2/3)')

    print(f'\nP1 (λ₂ négatif) : {okA1}/{totA1} puis {okA2}/{totA2} '
          f'→ {"CONFIRMÉE" if okA1 >= seuil * totA1 and okA2 >= seuil * totA2 else "RÉFUTÉE"}')
    print(f'P2 (grappes positif en grand) : {okB1}/{totB1} puis {okB2}/{totB2} '
          f'→ {"CONFIRMÉE" if okB1 >= seuil * totB1 and okB2 >= seuil * totB2 else "RÉFUTÉE"}')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    for f in failures[:8]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
