#!/usr/bin/env python3
"""Filtrations de complexes de drapeau et persistance H0/H1 sur F2.

Protocole v2 : seul le code-barres de longueur strictement positive est comparé ;
les barres [b,b) sont imprimées mais jamais contrôlées (artefacts de départage).
"""
import sys
from itertools import combinations


def all_cliques(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    out = []

    def rec(R, P):
        out.append(R)
        for v in sorted(P):
            rec(R + (v,), {w for w in P if w > v} & adj[v])

    rec((), frozenset(range(n)))
    return [c for c in out if c]


def birth(simplex, wV, wE):
    b = max(wV[v] for v in simplex)
    for a, c in combinations(simplex, 2):
        b = max(b, wE[(a, c)])
    return b


def order_key(item, alt):
    b, d, s = item
    return (b, d, tuple(-v for v in s)) if alt else (b, d, s)


def bar_key(bar):
    return (bar[0], float('inf') if bar[1] is None else bar[1])


def persistence(n, wV, wE, alt=False):
    items = [(birth(s, wV, wE), len(s) - 1, s) for s in all_cliques(n, list(wE))]
    items.sort(key=lambda x: order_key(x, alt))
    idx = {s: i for i, (_, _, s) in enumerate(items)}
    reduced, low = {}, {}
    for j, (_, d, s) in enumerate(items):
        col = {idx[f] for f in combinations(s, d)} if d > 0 else set()
        while col:
            p = max(col)
            if p in low:
                col ^= reduced[low[p]]
            else:
                low[p] = j
                reduced[j] = frozenset(col)
                break
    bars = {k: [] for k in range(4)}
    paired = set()
    for j, col in reduced.items():
        p = max(col)
        assert p not in reduced, 'pivot non créateur'
        paired.add(p)
        bars[items[p][1]].append((items[p][0], items[j][0]))
    for i, (b, d, _) in enumerate(items):
        if i not in reduced and i not in paired:
            bars[d].append((b, None))
    return {k: tuple(sorted(v, key=bar_key)) for k, v in bars.items()}


def positive(bars):
    return tuple(b for b in bars if b[1] is None or b[1] > b[0])


def zero_length(bars):
    return tuple(b for b in bars if b[1] is not None and b[1] == b[0])


def beta_bars(bars, k, t):
    return sum(1 for b, d in positive(bars[k]) if b <= t and (d is None or t < d))


def rank_f2(cols):
    pivots, rank = {}, 0
    for col in cols:
        col = set(col)
        while col:
            p = max(col)
            if p in pivots:
                col ^= pivots[p]
            else:
                pivots[p] = col
                rank += 1
                break
    return rank


def dim_count(simplices, k):
    return sum(1 for s in simplices if len(s) == k + 1)


def boundary_ranks(simplices):
    bydim = {}
    for s in simplices:
        bydim.setdefault(len(s) - 1, []).append(s)
    ranks = {}
    for k in range(1, 4):
        lower = {s: i for i, s in enumerate(bydim.get(k - 1, []))}
        ranks[k] = rank_f2([{lower[f] for f in combinations(s, k)} for s in bydim.get(k, [])])
    return ranks


def active(n, wV, wE, t):
    return [s for s in all_cliques(n, list(wE)) if birth(s, wV, wE) <= t]


def euler_counts(simplices):
    return sum((-1) ** (len(s) - 1) for s in simplices)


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


def components(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen, count = [False] * n, 0
    for s in range(n):
        if not seen[s]:
            count += 1
            stack, seen[s] = [s], True
            while stack:
                for y in adj[stack.pop()]:
                    if not seen[y]:
                        seen[y] = True
                        stack.append(y)
    return count


def relabel(edges, perm):
    return [(perm[u], perm[v]) for u, v in edges]


count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


CASES = [
    ('carré', 4, [0, 0, 0, 0], [(0, 1), (1, 2), (2, 3), (0, 3)], [0, 0, 0, 0],
     ((0, None),), ((0, None),), [1, 1, 1], [1, 1, 1]),
    ('carré+diag1', 4, [0, 0, 0, 0], [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2)], [0, 0, 0, 0, 1],
     ((0, None),), ((0, 1),), [1, 1, 1], [1, 0, 0]),
    ('pentagone+corde2', 5, [0] * 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4), (0, 2)],
     [0, 0, 0, 0, 0, 2], ((0, None),), ((0, None),), [1, 1, 1], [1, 1, 1]),
    ('deux carrés reliés', 8, [0] * 8,
     [(0, 1), (1, 2), (2, 3), (0, 3), (4, 5), (5, 6), (6, 7), (4, 7), (3, 4)], [0] * 9,
     ((0, None),), ((0, None), (0, None)), [1, 1, 1], [2, 2, 2]),
    ('triangle', 3, [0, 0, 0], [(0, 1), (1, 2), (0, 2)], [0, 0, 0],
     ((0, None),), (), [1, 1, 1], [0, 0, 0]),
    ('K4', 4, [0, 0, 0, 0], list(combinations(range(4), 2)), [0] * 6,
     ((0, None),), (), [1, 1, 1], [0, 0, 0]),
    ('carré+2diag2', 4, [0, 0, 0, 0],
     [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2), (1, 3)], [0, 0, 0, 0, 2, 2],
     ((0, None),), ((0, 2),), [1, 1, 1], [1, 1, 0]),
]


def main():
    thresholds = [0, 1, 2]
    for name, n, wV, edges, ew, exp0, exp1, expb0, expb1 in CASES:
        wE = {tuple(sorted(e)): w for e, w in zip(edges, ew)}
        bars = persistence(n, wV, wE)
        alt = persistence(n, wV, wE, alt=True)
        check(positive(bars[0]) == exp0, f'{name}: H0+ {positive(bars[0])}')
        check(positive(bars[1]) == exp1, f'{name}: H1+ {positive(bars[1])}')
        check((positive(alt[0]), positive(alt[1])) == (exp0, exp1), f'{name}: invariance départage')
        got0, got1 = [], []
        for t in thresholds:
            b0, b1 = beta_bars(bars, 0, t), beta_bars(bars, 1, t)
            got0.append(b0)
            got1.append(b1)
            simp = active(n, wV, wE, t)
            ranks = boundary_ranks(simp)
            nb = dim_count(simp, 1) - ranks.get(1, 0) - ranks.get(2, 0)
            check(b0 == components(n, edges), f'{name}: β0 parcours t={t}')
            check(b1 == nb, f'{name}: β1 rang t={t} ({b1} vs {nb})')
            check(sum((-1) ** k * beta_bars(bars, k, t) for k in range(4)) == euler_counts(simp),
                  f'{name}: Euler t={t}')
        check(got0 == expb0 and got1 == expb1, f'{name}: β0={got0} β1={got1}')
        print(f'{name}: H0+={positive(bars[0])} H1+={positive(bars[1])} '
              f'nulles={len(zero_length(bars[0]))+len(zero_length(bars[1]))} '
              f'β0={got0} β1={got1}')

    pairs4 = list(combinations(range(4), 2))
    perm = [2, 0, 3, 1]
    killed, with_triangle = 0, 0
    for mask in range(64):
        edges = [pairs4[i] for i in range(6) if mask >> i & 1]
        wV = [0, 0, 0, 0]
        wE = {tuple(sorted(e)): 1 for e in edges}
        bars = persistence(4, wV, wE)
        m, c = len(edges), components(4, edges)
        simp = active(4, wV, wE, 1)
        ranks = boundary_ranks(simp)
        check(beta_bars(bars, 0, 0) == 4 and beta_bars(bars, 1, 0) == 0, f'B{mask}: seuil 0')
        check(beta_bars(bars, 0, 1) == c, f'B{mask}: β0')
        check(beta_bars(bars, 1, 1) == m - 4 + c - ranks.get(2, 0), f'B{mask}: β1 formule')
        check(beta_bars(bars, 1, 1) == dim_count(simp, 1) - ranks.get(1, 0) - ranks.get(2, 0),
              f'B{mask}: β1 rang')
        check(sum((-1) ** k * beta_bars(bars, k, 1) for k in range(4)) == euler_counts(simp), f'B{mask}: Euler')
        check(d2_zero(simp), f'B{mask}: ∂∂=0')
        rbars = persistence(4, [wV[i] for i in perm],
                            {tuple(sorted(e)): 1 for e in relabel(edges, perm)})
        check((beta_bars(rbars, 0, 1), beta_bars(rbars, 1, 1)) == (beta_bars(bars, 0, 1), beta_bars(bars, 1, 1)),
              f'B{mask}: renommage')
        killed += (m - 4 + c) - beta_bars(bars, 1, 1)
        if any(all(tuple(sorted(e)) in wE for e in combinations(t, 2)) for t in combinations(range(4), 3)):
            with_triangle += 1
    print(f'\nLot B : 64 graphes ; classes H1 tuées par le remplissage = {killed} ; '
          f'graphes contenant un triangle = {with_triangle}')

    pairs5 = list(combinations(range(5), 2))
    for mask in range(1024):
        edges = [pairs5[i] for i in range(10) if mask >> i & 1]
        wV = [0] * 5
        wE = {tuple(sorted(e)): 0 for e in edges}
        bars = persistence(5, wV, wE)
        m, c = len(edges), components(5, edges)
        simp = active(5, wV, wE, 0)
        ranks = boundary_ranks(simp)
        check(beta_bars(bars, 0, 0) == c, f'C{mask}: β0')
        check(beta_bars(bars, 1, 0) == m - 5 + c - ranks.get(2, 0), f'C{mask}: β1 formule')
        check(sum((-1) ** k * beta_bars(bars, k, 0) for k in range(4)) == euler_counts(simp), f'C{mask}: Euler')

    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 3611:
        failures.append(f'nombre de contrôles {count} au lieu de 3611')
    for f in failures[:20]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
