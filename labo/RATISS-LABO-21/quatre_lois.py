#!/usr/bin/env python3
"""Cycle 21 : les quatre lois du noyau portfolio, mesurées et classées."""
import sys
from itertools import combinations, product
from math import log2

count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def clauses():
    return [tuple(s) for s in product([0, 1], repeat=3)]


def satisfiable(f):
    for a in product([0, 1], repeat=3):
        if all(any((a[i] == 1) == (s == 0) for i, s in enumerate(cl)) for cl in f):
            return True
    return False


def hamming(c1, c2):
    return sum(1 for a, b in zip(c1, c2) if a != b)


def graphe(f, eps):
    n = len(f)
    adj = {i: [] for i in range(n)}
    for i, j in combinations(range(n), 2):
        if hamming(f[i], f[j]) <= eps:
            adj[i].append(j)
            adj[j].append(i)
    return adj


def betti_graphe(adj):
    n = len(adj)
    vus, b0 = set(), 0
    for s in range(n):
        if s not in vus:
            b0 += 1
            pile = [s]
            vus.add(s)
            while pile:
                u = pile.pop()
                for v in adj[u]:
                    if v not in vus:
                        vus.add(v)
                        pile.append(v)
    aretes = sum(len(a) for a in adj.values()) // 2
    return b0, aretes - n + b0


def jacobi(a, tol=1e-12, itermax=200):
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


def hodge_lambda2(adj):
    aretes = [(u, v) for u in adj for v in adj[u] if u < v]
    idx = {e: k for k, e in enumerate(aretes)}
    m = len(aretes)
    if m == 0:
        return 0.0
    # B1 : sommets x aretes ; Delta1 = B1^T B1 (B2 = 0, pas de triangles)
    delta = [[0.0] * m for _ in range(m)]
    for e, (u, v) in enumerate(aretes):
        for k in range(m):
            delta[e][k] = 1.0 if e == k else 0.0
        delta[e][e] = 2.0
        for f2, (x, y) in enumerate(aretes):
            if f2 != e and len({u, v} & {x, y}) == 1:
                delta[e][f2] += 1.0
    spectre = jacobi(delta)
    non_nuls = [x for x in spectre if x > 1e-9]
    return min(non_nuls) if non_nuls else 0.0


def entropie(f):
    """Loi 3 : entropie des longueurs de barres de la filtration VR (poids = Hamming)."""
    n = len(f)
    aretes = [(i, j, hamming(f[i], f[j])) for i, j in combinations(range(n), 2)]
    longueurs = []
    for seuil in sorted({d for _, _, d in aretes}):
        actif = {i: [] for i in range(n)}
        for i, j, d in aretes:
            if d <= seuil:
                actif[i].append(j)
                actif[j].append(i)
        _, b1 = betti_graphe(actif)
        longueurs.append(b1 + 1)
    total = sum(longueurs)
    return -sum((l / total) * log2(l / total) for l in longueurs if l)


def main():
    cls = clauses()
    mes = {"loi1": {}, "loi2": {}, "loi3": {}}
    for mask in range(256):
        f = [cls[i] for i in range(8) if (mask >> i) & 1]
        sat = satisfiable(f)
        adj = graphe(f, 1)
        b0, b1 = betti_graphe(adj)
        aretes = sum(len(a) for a in adj.values()) // 2
        check(b1 == aretes - len(f) + b0, f'A mask={mask}: identité d’Euler')

        perm = {0: 1, 1: 2, 2: 0}
        fp = [tuple(cl[i] for i in [2, 0, 1]) for cl in f]
        adjp = graphe(fp, 1)
        check((b0, b1) == betti_graphe(adjp), f'B mask={mask}: loi 1 non invariante')

        l2 = hodge_lambda2(adj)
        l2p = hodge_lambda2(adjp)
        check(abs(l2 - l2p) < 1e-9, f'C mask={mask}: spectre non invariant')

        mes["loi1"].setdefault((b0, b1, 0), set()).add(sat)
        mes["loi2"].setdefault(round(l2, 6), set()).add(sat)
        mes["loi3"].setdefault(round(entropie(f), 6), set()).add(sat)

    print('Loi 1 (β à ε=1) — valeurs distinctes, collisions mixtes :')
    for nom, d in mes.items():
        coll = {k: v for k, v in d.items() if len(v) > 1}
        print(f'  {nom} : {len(d):3d} valeurs distinctes sur 256, {len(coll)} collision(s) mixte(s)')
    print('\nClassement par pouvoir de distinction :',
          ' > '.join(sorted(mes, key=lambda k: -len(mes[k]))))
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 768:
        failures.append(f'nombre de contrôles {count} au lieu de 768')
    for f in failures[:8]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
