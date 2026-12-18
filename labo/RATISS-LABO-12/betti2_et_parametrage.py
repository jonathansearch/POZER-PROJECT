#!/usr/bin/env python3
"""Cycle 12 : beta2 non nul, identité d'Euler complète, et dépendance au paramétrage."""
import sys
from fractions import Fraction
from itertools import combinations
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'RATISS-LABO-07'))
from persistance_drapeau import (all_cliques, boundary_ranks, dim_count,  # noqa: E402
                                 persistence, positive, rank_f2)

F = Fraction
count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def betti_ranks(simplices):
    ranks = boundary_ranks(simplices)
    return {k: dim_count(simplices, k) - ranks.get(k, 0) - ranks.get(k + 1, 0) for k in range(4)}


def euler_counts(simplices):
    return sum((-1) ** (len(s) - 1) for s in simplices)


def active(n, wV, wE, t):
    return [s for s in all_cliques(n, list(wE)) if s
            and max([wV[v] for v in s] + [wE[e] for e in combinations(s, 2)]) <= t]


def d2_zero(simplices):
    for s in simplices:
        k = len(s) - 1
        if k < 2:
            continue
        total = set()
        for f in combinations(s, k):
            for g in combinations(f, k - 1):
                total ^= {g}
        if total:
            return False
    return True


def grid_graph(m, n):
    idx = {(i, j): i * n + j for i in range(m) for j in range(n)}
    edges = []
    for i in range(m):
        for j in range(n):
            if i + 1 < m:
                edges.append((idx[(i, j)], idx[(i + 1, j)]))
            if j + 1 < n:
                edges.append((idx[(i, j)], idx[(i, j + 1)]))
    return m * n, edges


def partitions(n, maxp=None):
    maxp = n if maxp is None else maxp
    if n == 0:
        yield ()
    else:
        for k in range(min(n, maxp), 0, -1):
            for rest in partitions(n - k, k):
                yield (k,) + rest


def multipartite(sizes):
    parts, v = [], 0
    for s in sizes:
        parts.append(list(range(v, v + s)))
        v += s
    edges = [(a, b) for p, q in combinations(parts, 2) for a in p for b in q]
    return v, edges


def bars_of(n, edges, wE):
    return persistence(n, [0] * n, wE)


def sqrt_bounds(k, bits):
    r = isqrt(k << (2 * bits))
    return F(r, 1 << bits), F(r + 1, 1 << bits)


def dist_greater(a, b, c, e):
    """sqrt(a)-sqrt(b) > sqrt(c)-sqrt(e) ? décision exacte par intervalles."""
    for bits in (40, 80, 160, 320, 640):
        la, ha = sqrt_bounds(a, bits)
        lb, hb = sqrt_bounds(b, bits)
        lc, hc = sqrt_bounds(c, bits)
        le, he = sqrt_bounds(e, bits)
        if la - hb > hc - le:
            return True
        if lc - he > ha - lb:
            return False
    raise AssertionError('comparaison non décidée')


def main():
    # ---------- Lot A : grilles ----------
    for m in range(2, 6):
        for n in range(2, 6):
            v, edges = grid_graph(m, n)
            simp = [s for s in all_cliques(v, edges) if s]
            b = betti_ranks(simp)
            wE = {tuple(sorted(e)): 0 for e in edges}
            bars = bars_of(v, edges, wE)
            check(b[1] == (m - 1) * (n - 1), f'A{m}x{n}: β1={b[1]}')
            check(b[2] == 0, f'A{m}x{n}: β2={b[2]}')
            check(sum(1 for x in positive(bars[1]) if x[1] is None or x[1] > x[0]) == b[1],
                  f'A{m}x{n}: barres vs rang')
            check(euler_counts(simp) == sum((-1) ** k * b[k] for k in range(4)),
                  f'A{m}x{n}: Euler')

    # ---------- Lot B : multipartis ----------
    cases = [p for k in (5, 6) for p in partitions(k) if len(p) <= 4]
    octaedre = None
    for sizes in cases:
        v, edges = multipartite(sizes)
        simp = [s for s in all_cliques(v, edges) if s]
        b = betti_ranks(simp)
        wE = {tuple(sorted(e)): 0 for e in edges}
        bars = bars_of(v, edges, wE)
        from_bars = {k: sum(1 for x in positive(bars[k]) if x[1] is None or x[1] > x[0])
                     for k in range(4)}
        check(from_bars == b, f'B{sizes}: barres {from_bars} vs rangs {b}')
        check(euler_counts(simp) == sum((-1) ** k * b[k] for k in range(4)), f'B{sizes}: Euler')
        check(d2_zero(simp), f'B{sizes}: ∂∂=0')
        perm = list(reversed(range(v)))
        redges = [tuple(sorted((perm[u], perm[w]))) for u, w in edges]
        rb = betti_ranks([s for s in all_cliques(v, redges) if s])
        check(rb == b, f'B{sizes}: renommage')
        if sizes == (2, 2, 2):
            octaedre = (b, simp)
    check(octaedre[0][2] == 1, f'octaèdre: β2={octaedre[0][2]}')
    check(octaedre[0][1] == 0, f'octaèdre: β1={octaedre[0][1]}')

    # ---------- Lot C : naissance d'une classe H2 ----------
    v, edges = multipartite((2, 2, 2))
    wE = {tuple(sorted(e)): (1 if tuple(sorted(e)) == (0, 2) else 0) for e in edges}
    bars = persistence(v, [0] * v, wE)
    check(betti_ranks(active(v, [0] * v, wE, 0))[2] == 0, 'C: β2(0)')
    check(betti_ranks(active(v, [0] * v, wE, 1))[2] == 1, 'C: β2(1)')
    check(positive(bars[2]) == ((1, None),), f'C: barres H2 {positive(bars[2])}')
    check(betti_ranks(active(v, [0] * v, wE, 0))[1] == 0
          and betti_ranks(active(v, [0] * v, wE, 1))[1] == 0, 'C: β1')

    # ---------- Lot D : VR et paramétrage ----------
    grid3 = [(F(x), F(y)) for x in range(3) for y in range(3)]
    quads = list(combinations(grid3, 4))
    argmax_diffs = 0
    exemple = None
    for i, q in enumerate(quads):
        n = len(q)
        wE = {tuple(sorted((a, b))): (q[a][0] - q[b][0]) ** 2 + (q[a][1] - q[b][1]) ** 2
              for a, b in combinations(range(n), 2)}
        edges = list(wE)
        bars = positive(persistence(n, [0] * n, wE)[1])
        perm = [2, 3, 0, 1]
        qp = [q[perm[j]] for j in range(n)]
        wEp = {tuple(sorted((a, b))): (qp[a][0] - qp[b][0]) ** 2 + (qp[a][1] - qp[b][1]) ** 2
               for a, b in combinations(range(n), 2)}
        check(positive(persistence(n, [0] * n, wEp)[1]) == bars, f'D{i}: permutation')
        qt = [(p[0] + 7, p[1] - 5) for p in q]
        wEt = {tuple(sorted((a, b))): (qt[a][0] - qt[b][0]) ** 2 + (qt[a][1] - qt[b][1]) ** 2
               for a, b in combinations(range(n), 2)}
        check(positive(persistence(n, [0] * n, wEt)[1]) == bars, f'D{i}: translation')
        qs = [(2 * p[0], 2 * p[1]) for p in q]
        wEs = {tuple(sorted((a, b))): (qs[a][0] - qs[b][0]) ** 2 + (qs[a][1] - qs[b][1]) ** 2
               for a, b in combinations(range(n), 2)}
        check(positive(persistence(n, [0] * n, wEs)[1])
              == tuple((4 * b, None if d is None else 4 * d) for b, d in bars), f'D{i}: λ=2')
        seuils = sorted({b for b, _ in bars} | {d for _, d in bars if d is not None})
        ok = True
        for t in seuils:
            act = active(n, [0] * n, wE, t)
            nb = sum(1 for b, d in bars if b <= t and (d is None or t < d))
            ok = ok and nb == betti_ranks(act)[1]
        check(ok, f'D{i}: barres vs rang aux seuils')
        finis = [(b, d) for b, d in bars if d is not None]
        if len(finis) > 1:
            i_sq = max(range(len(finis)), key=lambda j: finis[j][1] - finis[j][0])
            i_di = 0
            for j in range(1, len(finis)):
                b1, d1 = finis[j]
                b0, d0 = finis[i_di]
                if dist_greater(d1, b1, d0, b0):
                    i_di = j
            if i_sq != i_di:
                argmax_diffs += 1
                if exemple is None:
                    exemple = (q, finis, i_sq, i_di)

    # ---------- Lot E : filtration explicite, deux barres croisées ----------
    edges = [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2), (4, 5), (5, 6), (6, 7), (4, 7), (4, 6)]
    poids = [0, 0, 0, 0, 4, 16, 16, 16, 16, 25]
    wE = {e: w for e, w in zip(edges, poids)}
    barsE = positive(persistence(8, [0] * 8, wE)[1])
    finis = [(b, d) for b, d in barsE if d is not None]
    l2 = max(d - b for b, d in finis)
    best = finis[0]
    for cand in finis[1:]:
        if dist_greater(cand[1], cand[0], best[1], best[0]):
            best = cand
    i_sq = max(range(len(finis)), key=lambda j: finis[j][1] - finis[j][0])
    check(barsE == ((0, 4), (16, 25)), f'E: barres {barsE}')
    check(l2 == 9, f'E: L2max={l2}')
    check(best == (0, 4), f'E: argmax distance {best}')
    check(i_sq != finis.index(best), f'E: argmaxs identiques')

    print(f'Lot A : 16 grilles ; Lot B : {len(cases)} multipartis ; Lot C : octaèdre ; '
          f'Lot D : {len(quads)} nuages ; Lot E : filtration explicite')
    multi = sum(1 for q in quads
                if sum(1 for b, d in positive(persistence(4, [0] * 4, {
                    tuple(sorted((a, b))): (q[a][0] - q[b][0]) ** 2 + (q[a][1] - q[b][1]) ** 2
                    for a, b in combinations(range(4), 2)})[1]) if d is not None) > 1)
    print(f'\nDiagnostic P_sig sur les nuages : cas avec plus d\'une barre finie = {multi}/126 ; '
          f'argmax différent = {argmax_diffs}/126')
    if exemple:
        q, finis, i_sq, i_di = exemple
        print(f'  exemple : barres finies {finis} ; argmax d² = {i_sq}, argmax distance = {i_di}')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 638:
        failures.append(f'nombre de contrôles {count} au lieu de 638')
    for f in failures[:20]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
