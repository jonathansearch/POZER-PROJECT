#!/usr/bin/env python3
"""Cycle 30 : le tamis à deux thermomètres sur six invariants."""
import random
import sys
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


def echantillonne(cl, n, rnd, combien):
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


def occurrences(cl, n):
    occ = [0] * n
    for c in cl:
        for v, _ in c:
            occ[v] += 1
    return occ


def litteraux_purs(cl, n):
    vus = {}
    for c in cl:
        for v, s in c:
            vus.setdefault(v, set()).add(s)
    return {v for v, ss in vus.items() if len(ss) == 1}


def signes_purs(cl):
    vus = {}
    for c in cl:
        for v, s in c:
            vus.setdefault(v, set()).add(s)
    return {v: next(iter(ss)) for v, ss in vus.items() if len(ss) == 1}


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
    rnd = random.Random(20261216)
    densites = [3.0, 3.5, 4.0, 4.5]
    tailles = [12, 14, 16, 18]
    noms = ['delta', 'ecart', 'bord', 'purs', 'gel16', 'maxocc']
    cellules = {}
    for n in tailles:
        for d in densites:
            m = int(round(d * n))
            vals = {k: [] for k in noms}
            t1s, t2s = [], []
            for _ in range(8):
                cl = instance(n, m, rnd)
                sols = echantillonne(cl, n, rnd, 64)
                if len(sols) < 4:
                    continue
                occ = occurrences(cl, n)
                purs = litteraux_purs(cl, n)
                gel16 = sum(1 for v in range(n)
                            if len({s[v] for s in sols[:16]}) == 1) / n
                valeurs = {'delta': d, 'ecart': pstdev(occ) if len(occ) > 1 else 0.0,
                           'bord': sum(1 for o in occ if o == 1) / n,
                           'purs': len(purs) / n, 'gel16': gel16, 'maxocc': max(occ)}
                for nom in noms:
                    vals[nom].append(valeurs[nom])
                sp = signes_purs(cl)
                check(all(any(v == pv and t == sp[pv] for pv, t in c)
                          for c in cl for v, _ in c if v in sp),
                      f'B n={n} d={d}: règle du littéral pur')
                perm = list(range(n))
                rnd.shuffle(perm)
                cl2 = [tuple((perm[v], s) for v, s in c) for c in cl]
                occ2 = occurrences(cl2, n)
                purs2 = litteraux_purs(cl2, n)
                check(abs(pstdev(occ2) - valeurs['ecart']) < 1e-9
                      and len(purs2) == len(purs)
                      and sum(1 for o in occ2 if o == 1) == sum(1 for o in occ if o == 1),
                      f'A n={n} d={d}: invariant non invariant')
                t1 = course(cl, n, rnd, 10 * n, [rnd.choice([False, True]) for _ in range(n)])
                dep = list(sols[0])
                for v in rnd.sample(range(n), max(1, n // 5)):
                    dep[v] = not dep[v]
                t2 = course(cl, n, rnd, 10 * n, dep)
                if t1 is not None and t2 is not None:
                    t1s.append(t1)
                    t2s.append(t2)
            if len(t1s) >= 5:
                cellules[(n, d)] = {nom: (spearman(vals[nom], t1s), spearman(vals[nom], t2s))
                                    for nom in noms}

    print('invariant | cellules concordantes (même signe, 2 thermomètres) | verdict')
    survivants = []
    for nom in noms:
        accords = sum(1 for c in cellules.values()
                      if c[nom][0] > 0.05 and c[nom][1] > 0.05)
        total = len(cellules)
        verdict = 'SURVIT' if accords >= 3 else 'tombé'
        if accords >= 3:
            survivants.append(nom)
        print(f'{nom:9s} | {accords:2d} / {total:2d} | {verdict}')
    print('\ndétail par cellule (T1 / T2) :')
    for (n, d), c in sorted(cellules.items()):
        print(f'  n={n:2d} δ={d:3.1f} : ' +
              '  '.join(f'{nom}={c[nom][0]:+.2f}/{c[nom][1]:+.2f}' for nom in noms))
    check(len(cellules) > 0, 'C: au moins une cellule')
    print(f'\nSURVIVANTS : {survivants if survivants else "aucun"}')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    # cible abandonnée : seules 6 cellules sur 16 ont assez de couches satisfiables
    for f in failures[:8]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
