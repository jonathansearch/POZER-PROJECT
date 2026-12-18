#!/usr/bin/env python3
"""Cycle 09 : unités de Z/nZ, graphe multiplicatif et beta0 = tau(n)."""
import sys
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'RATISS-LABO-07'))
from persistance_drapeau import rank_f2  # noqa: E402


def units(n):
    return [u for u in range(1, n) if gcd(u, n) == 1]


def tau(n):
    return sum(1 for d in range(1, n + 1) if n % d == 0)


def graph_mult(n):
    edges = set()
    for x in range(n):
        for u in units(n):
            y = (u * x) % n
            if x != y:
                edges.add((min(x, y), max(x, y)))
    return edges


def components(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    seen, comps = [False] * n, []
    for s in range(n):
        if not seen[s]:
            stack, cur, seen[s] = [s], set(), True
            while stack:
                x = stack.pop()
                cur.add(x)
                for y in adj[x]:
                    if not seen[y]:
                        seen[y] = True
                        stack.append(y)
            comps.append(frozenset(cur))
    return comps


def gcd_classes(n):
    return {frozenset(x for x in range(n) if gcd(x, n) == g)
            for g in range(1, n + 1) if n % g == 0}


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
        comps = components(n, edges)
        beta0 = len(comps)
        beta1_rank = len(edges) - rank_f2([{u, v} for u, v in edges])
        check(beta0 == tau(n), f'A{n}: β0={beta0} τ={tau(n)}')
        check(set(comps) == gcd_classes(n), f'A{n}: classes pgcd')
        check(beta1_rank == len(edges) - n + beta0, f'A{n}: cyclomatique')
        u = max(units(n))
        image = {(min((u * x) % n, (u * y) % n), max((u * x) % n, (u * y) % n)) for x, y in edges}
        check(image == edges, f'A{n}: automorphisme u={u}')

    primes = [p for p in range(2, 201) if all(p % d for d in range(2, p))]
    for p in primes:
        edges = graph_mult(p)
        beta1 = len(edges) - rank_f2([{u, v} for u, v in edges])
        check(beta1 == (p - 2) * (p - 3) // 2, f'B{p}: β1={beta1}')

    pairs = [(a, b) for a in range(2, 101) for b in range(a + 1, 101)
             if gcd(a, b) == 1 and a * b <= 100]
    needed = {x for pair in pairs for x in (pair[0], pair[1], pair[0] * pair[1])}
    b0 = {n: len(components(n, graph_mult(n))) for n in needed}
    for a, b in pairs:
        check(b0[a * b] == b0[a] * b0[b], f'C({a},{b}): {b0[a*b]} vs {b0[a]}*{b0[b]}')

    for x in range(15):
        for y in range(15):
            check((x + y) % 3 == (x % 3 + y % 3) % 3 and (x + y) % 5 == (x % 5 + y % 5) % 5,
                  f'D({x},{y}): somme')
            check((x * y) % 3 == (x % 3 * y % 3) % 3 and (x * y) % 5 == (x % 5 * y % 5) % 5,
                  f'D({x},{y}): produit')

    print(f'Lot A : 199 valeurs de n ; β0=τ(n) partout')
    print(f'Lot B : {len(primes)} premiers ; β1=(p−2)(p−3)/2 partout')
    print(f'Lot C : {len(pairs)} couples ; β0(ab)=β0(a)·β0(b) partout')
    print('Lot D : n=15, 225 couples, morphismes mod 3 et mod 5')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 1372:
        failures.append(f'nombre de contrôles {count} au lieu de 1 372')
    for f in failures[:20]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
