#!/usr/bin/env python3
"""Cycle 09b : beta1(G^x_n) = somme sur m|n de beta1(H_m), et Classe_g(n) = H_{n/g}."""
import sys
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'RATISS-LABO-07'))
from persistance_drapeau import rank_f2  # noqa: E402


def units(m):
    return [u for u in range(1, m) if gcd(u, m) == 1]


def graph_mult(n):
    edges = set()
    for x in range(n):
        for u in units(n):
            y = (u * x) % n
            if x != y:
                edges.add((min(x, y), max(x, y)))
    return edges


def H(m):
    """Graphe des unités de Z/mZ ; H(1) est le sommet 0 seul."""
    if m == 1:
        return {0}, set()
    verts = set(units(m))
    edges = set()
    for x in verts:
        for u in units(m):
            y = (u * x) % m
            if x != y:
                edges.add((min(x, y), max(x, y)))
    return verts, edges


def beta1(vertices, edges):
    idx = {v: i for i, v in enumerate(sorted(vertices))}
    return len(edges) - rank_f2([{idx[u], idx[v]} for u, v in edges])


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def main():
    for n in range(2, 201):
        edges = graph_mult(n)
        left = beta1(set(range(n)), edges)
        right = sum(beta1(*H(m)) for m in divisors(n))
        check(left == right, f'A{n}: β1={left} vs Σ={right}')

    for n in range(2, 201):
        ok = True
        for g in divisors(n):
            m = n // g
            cls = {x for x in range(n) if gcd(x, n) == g}
            verts, hedges = H(m)
            if {x // g for x in cls} != verts:
                ok = False
            image = {(min((u // g), (v // g)), max((u // g), (v // g)))
                     for u, v in graph_mult(n) if u in cls}
            if image != hedges:
                ok = False
        check(ok, f'B{n}: isomorphisme des classes')

    print(f'Lot A : 199 valeurs de n ; décomposition β1 vérifiée')
    print(f'Lot B : 199 valeurs de n ; Classe_g(n) ≅ H_(n/g) vérifié')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 398:
        failures.append(f'nombre de contrôles {count} au lieu de 398')
    for f in failures[:20]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
