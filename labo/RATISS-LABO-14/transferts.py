#!/usr/bin/env python3
"""Cycle 14 : ce que les transferts distinguent — graphe des transferts, pgcd, demi-rotation.

La vision de Jonathan (transfers sur un triangle) est transformée en graphes calculables.
"""
import sys

from math import comb, gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'RATISS-LABO-07'))
from persistance_drapeau import rank_f2  # noqa: E402

count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


# ---------- outils ----------
def compositions(n):
    return [(a, b, n - a - b) for a in range(n + 1) for b in range(n - a + 1)]


def graph(n, preserve_gcd):
    states = compositions(n)
    idx = {s: i for i, s in enumerate(states)}
    edges = set()
    for s in states:
        g = gcd(*s)
        for i in range(3):
            for j in range(3):
                if i == j or s[i] == 0:
                    continue
                t = list(s)
                t[i] -= 1
                t[j] += 1
                t = tuple(t)
                if preserve_gcd and gcd(*t) != g:
                    continue
                edges.add((min(idx[s], idx[t]), max(idx[s], idx[t])))
    return states, sorted(edges)


def beta0(n_states, edges):
    return n_states - rank_f2([{u, v} for u, v in edges])


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mu(n):
    if n == 1:
        return 1
    m, p, k = n, 2, 0
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            k += 1
        p += 1
    if m > 1:
        k += 1
    return -1 if k % 2 else 1


def f_primitives(m):
    """Nombre de compositions de m en 3 parts de pgcd 1."""
    return sum(mu(e) * comb(m // e + 2, 2) for e in divisors(m))


def main():
    # ---------- Lot A ----------
    for n in range(3, 41):
        states, edges = graph(n, False)
        check(beta0(len(states), edges) == 1, f'A1 N={n}: β0={beta0(len(states), edges)}')

    for n in range(3, 61):
        states, edges = graph(n, True)
        attendu = 1 + sum(1 for s in states if gcd(*s) > 1)
        check(beta0(len(states), edges) == attendu, f'A2 N={n}')

    for n in range(3, 61):
        states, edges = graph(n, True)
        formule = 1 + sum(f_primitives(n // d) for d in divisors(n) if d >= 2)
        check(beta0(len(states), edges) == formule, f'A3 N={n}')

    for n in range(3, 31):
        states, edges = graph(n, True)
        deg = [0] * len(states)
        for u, v in edges:
            deg[u] += 1
            deg[v] += 1
        ok = all(deg[i] == 0 for i, s in enumerate(states) if gcd(*s) > 1)
        check(ok, f'A4 N={n}: état pgcd>1 isolé')

    for n in range(3, 61):
        states, edges = graph(n, True)
        prim = [i for i, s in enumerate(states) if gcd(*s) == 1]
        par = {i: i for i in prim}

        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x

        for u, v in edges:
            if u in par and v in par:
                ru, rv = find(u), find(v)
                if ru != rv:
                    par[ru] = rv
        check(len({find(i) for i in prim}) == 1, f'A5 N={n}: pgcd 1 connexe')

    # ---------- Lot B ----------
    triplets = [t for n in range(13) for t in compositions(n)]
    for t in triplets:
        centre = sum(x % 2 for x in t)
        apres = tuple(x // 2 for x in t)
        check(sum(apres) * 2 + centre == sum(t), f'B1 {t}')

    for n in range(1, 41):
        t, centres = (n, 0, 0), []
        while any(t):
            centres.append(sum(x % 2 for x in t))
            t = tuple(x // 2 for x in t)
        check(sum(2 ** (k - 1) * c for k, c in enumerate(centres, 1)) == n, f'B2 N={n}')

    t = (2, 2, 2)
    check(tuple(x // 2 for x in t) == (1, 1, 1) and sum(x % 2 for x in t) == 0, 'B3 2,2,2')

    for t in triplets:
        c1 = sum(x % 2 for x in t)
        t1 = tuple(x // 2 for x in t)
        c2 = sum(x % 2 for x in t1)
        t2 = tuple(x // 2 for x in t1)
        check(sum(t2) * 4 + c1 + 2 * c2 == sum(t), f'B4 {t}')

    # ---------- Lot C ----------
    def best_circuit(d):
        cities = range(4)
        tours = [(0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3)]
        costs = [sum(d[t[i]][t[(i + 1) % 4]] for i in range(4)) for t in tours]
        return tours, costs, min(costs)

    d1 = [[0, 19, 1, 19], [19, 0, 19, 1], [1, 19, 0, 19], [19, 1, 19, 0]]
    d2 = [[0, 19, 30, 19], [19, 0, 19, 30], [30, 19, 0, 19], [19, 30, 19, 0]]
    tours, c1, b1 = best_circuit(d1)
    _, c2, b2 = best_circuit(d2)
    check(c1[0] == 76, f'C1 contour {c1[0]}')
    check(b1 == 40, f'C2 meilleur {b1}')
    check(c2[0] == 76, f'C3 contour {c2[0]}')
    check(b2 == 76, f'C4 meilleur {b2}')
    recette = ((76 - 45 - 1) * 6) // 4
    check(recette == 45 and b1 != recette and b2 != recette, 'C5 recette aveugle à l’instance')
    check(len({tuple(t) for t in tours}) == 3 and len(tours) == 3, 'C6 trois circuits')

    # ---------- Lot D ----------
    for n in range(3, 31):
        states, edges = graph(n, False)
        deg = [0] * len(states)
        for u, v in edges:
            deg[u] += 1
            deg[v] += 1
        check(sum(1 for x in deg if x % 2) % 2 == 0, f'D1 N={n}: poignées de main')

    for n in range(3, 31):
        states, edges = graph(n, False)
        adj = {i: [] for i in range(len(states))}
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        for i in adj:
            adj[i].sort()
        odd = {i for i in adj if len(adj[i]) % 2}
        ok = True
        for start in odd:
            cur, prev = start, None
            for _ in range(10 * len(states) + 10):
                nxt = [x for x in adj[cur] if x != prev]
                if not nxt:
                    ok = False
                    break
                prev, cur = cur, nxt[0]
                if cur != start and cur in odd:
                    break
            else:
                ok = False
            if cur == start or cur not in odd:
                ok = False
        check(ok, f'D2 N={n}: deuxième bout trouvé')

    print('Lot A : graphe des transferts libre (N=3..40) et restreint (N=3..60)')
    print('Lot B : demi-rotation, identité binaire, composition (455 triplets)')
    print('Lot C : voyageur à 4 villes, deux instances de contour 76')
    print('Lot D : poignées de main et marche vers le deuxième bout (N=3..30)')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 1253:
        failures.append(f'nombre de contrôles {count} au lieu de 1 253')
    for f in failures[:20]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
