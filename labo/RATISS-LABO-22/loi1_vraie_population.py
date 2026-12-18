#!/usr/bin/env python3
"""Cycle 22 : la loi 1 (ITC) confrontée à une population où l'insatisfiabilité est massive."""
import random
import sys
from itertools import combinations, product
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'RATISS-LABO-07'))
from persistance_drapeau import all_cliques, boundary_ranks, dim_count  # noqa: E402

count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def toutes_clauses(n=4):
    out = []
    for manquante in range(n):
        vars_ = [v for v in range(n) if v != manquante]
        for signes in product([0, 1], repeat=3):
            # clause : litteral (v, signe) ; falsifiee par l'affectation v=signe
            falsif = set()
            for a in product([0, 1], repeat=n):
                if all(a[v] == s for v, s in zip(vars_, signes)):
                    falsif.add(a)
            out.append(frozenset(falsif))
    return out


def distance(c1, c2):
    return min(sum(1 for x, y in zip(a, b) if x != y) for a in c1 for b in c2)


def satisfiable(f):
    for a in product([0, 1], repeat=4):
        if all(a not in cl for cl in f):
            return True
    return False


def graphe(f, eps=1):
    n = len(f)
    aretes = set()
    for i, j in combinations(range(n), 2):
        if distance(f[i], f[j]) <= eps:
            aretes.add((i, j))
    return aretes


def betti(f, eps=1):
    n = len(f)
    aretes = graphe(f, eps)
    simp = [s for s in all_cliques(n, list(aretes)) if s]
    r = boundary_ranks(simp)
    return tuple(dim_count(simp, k) - r.get(k, 0) - r.get(k + 1, 0) for k in range(3))


def beta0_parcours(f, eps=1):
    n = len(f)
    aretes = graphe(f, eps)
    adj = {i: [] for i in range(n)}
    for a, b in aretes:
        adj[a].append(b)
        adj[b].append(a)
    vus, comp = set(), 0
    for s in range(n):
        if s not in vus:
            comp += 1
            pile = [s]
            vus.add(s)
            while pile:
                u = pile.pop()
                for v in adj[u]:
                    if v not in vus:
                        vus.add(v)
                        pile.append(v)
    return comp


def cone(f, eps=1):
    n = len(f)
    aretes = graphe(f, eps)
    return any(len([1 for (a, b) in aretes if a == v or b == v]) == n - 1 for v in range(n))


def permute(cl, perm):
    return frozenset(tuple(a[perm[i]] for i in range(4)) for a in cl)


def main():
    cls = toutes_clauses()
    rnd = random.Random(20261216)
    mes = {}
    n_cones = [0]
    n_sat = 0
    total = 2000
    for _ in range(total):
        m = rnd.choice([16, 18, 20, 22])
        f = rnd.sample(cls, m)
        sat = satisfiable(f)
        n_sat += sat
        b = betti(f)
        if cone(f):
            n_cones[0] += 1
        check(b[0] == beta0_parcours(f), 'A: β₀ moteur = β₀ parcours')
        perm = [1, 2, 3, 0]
        check(b == betti([permute(c, perm) for c in f]), 'B: invariance par permutation')
        mes.setdefault(b, set()).add(sat)

    coll = {k: v for k, v in mes.items() if len(v) > 1}
    ambigus = sum(1 for _ in [0])
    print(f'{total} instances ; satisfaisables = {n_sat}, insatisfaisables = {total - n_sat}')
    print(f'instances qui sont des cônes : {n_cones[0]} / {total}')
    print(f'signatures de la loi 1 : {len(mes)} valeurs distinctes')
    print(f'collisions mixtes SAT/non-SAT : {len(coll)}')
    for k, v in list(coll.items())[:5]:
        print(f'  {k} -> {v}')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 4000:
        failures.append(f'nombre de contrôles {count} au lieu de 4000')
    for f in failures[:5]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
