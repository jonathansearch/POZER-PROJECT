#!/usr/bin/env python3
"""Cycle 27 : le backbone prédit-il la difficulté, à épaisseur fixée ?"""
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


def solutions(cl, n, limite=300000):
    """Énumère toutes les solutions (petites tailles)."""
    out = []
    for a in product([False, True], repeat=n):
        if all(any(a[v] == s for v, s in c) for c in cl):
            out.append(a)
    return out


def compter_dpll(cl, n, limite=2000000):
    """Compte exactement les solutions, points libres compris."""
    cpt = [0]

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

    def rec(cl, libres):
        cpt[0] += 1
        if cpt[0] > limite:
            raise RuntimeError('limite')
        if not cl:
            return 2 ** len(libres)
        for c in cl:
            if len(c) == 1:
                v, val = c[0]
                sub = simplifie(cl, v, val)
                if sub is None:
                    return 0
                return rec(sub, libres - {v})
        freq = {}
        for c in cl:
            for v, _ in c:
                if v in libres:
                    freq[v] = freq.get(v, 0) + 1
        v = max(freq, key=freq.get)
        tot = 0
        for val in (True, False):
            sub = simplifie(cl, v, val)
            if sub is not None:
                tot += rec(sub, libres - {v})
        return tot

    try:
        return rec(cl, set(range(n)))
    except RuntimeError:
        return None


def backbone(sols, n):
    if not sols:
        return 0.0
    figes = 0
    for v in range(n):
        vals = {s[v] for s in sols}
        if len(vals) == 1:
            figes += 1
    return figes / n


def walksat(cl, n, rnd, max_flips):
    affect = [rnd.choice([False, True]) for _ in range(n)]
    occ = {v: [k for k, c in enumerate(cl) if any(x == v for x, _ in c)] for v in range(n)}

    def sats(k):
        return any(affect[x] == t for x, t in cl[k])

    sat = [sats(k) for k in range(len(cl))]
    for f in range(max_flips):
        unsat = [k for k in range(len(cl)) if not sat[k]]
        if not unsat:
            return f, True
        k = rnd.choice(unsat)
        if rnd.random() < 0.3:
            v = rnd.choice(cl[k])[0]
        else:
            best, bv = -1, cl[k][0][0]
            for v0, _ in cl[k]:
                avant = sum(1 for j in occ[v0] if sat[j])
                affect[v0] = not affect[v0]
                apres = sum(1 for j in occ[v0] if sats(j))
                affect[v0] = not affect[v0]
                if apres - avant > best:
                    best, bv = apres - avant, v0
            v = bv
        affect[v] = not affect[v]
        for j in occ[v]:
            sat[j] = sats(j)
    return max_flips, not any(not s for s in sat)


def rang(xs):
    ordre = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(ordre):
        j = i
        while j + 1 < len(ordre) and xs[ordre[j + 1]] == xs[ordre[i]]:
            j += 1
        for k in range(i, j + 1):
            r[ordre[k]] = (i + j) / 2
        i = j + 1
    return r


def spearman(xs, ys):
    if len(xs) < 3:
        return 0.0
    rx, ry = rang(xs), rang(ys)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    dx = sum((a - mx) ** 2 for a in rx) ** 0.5
    dy = sum((b - my) ** 2 for b in ry) ** 0.5
    return num / (dx * dy) if dx and dy else 0.0


def main():
    rnd = random.Random(20261216)
    densites = [3.5 + 0.5 * k for k in range(6)]
    par_densite = {d: ([], []) for d in densites}
    for n in range(8, 14):
        for d in densites:
            m = int(round(d * n))
            for _ in range(12):
                cl = instance(n, m, rnd)
                sols = solutions(cl, n)
                check(compter_dpll(cl, n) == len(sols), f'B n={n} d={d}')
                bb = backbone(sols, n)
                perm = list(range(n))
                rnd.shuffle(perm)
                cl2 = [tuple((perm[v], s) for v, s in c) for c in cl]
                check(abs(backbone(solutions(cl2, n), n) - bb) < 1e-12, f'A n={n} d={d}')
                if sols:
                    f, ok = walksat(cl, n, rnd, 10 * n)
                    if ok:
                        par_densite[d][0].append(bb)
                        par_densite[d][1].append(f)

    print('δ      | points | corrélation backbone / transferts')
    effectifs = []
    for d in densites:
        bbs, ts = par_densite[d]
        rho = spearman(bbs, ts)
        effectifs.append(len(bbs))
        if d <= 5.5:
            check(rho > 0, f'C d={d}: ρ = {rho:.3f}')
        print(f'{d:4.1f}   | {len(bbs):6d} | {rho:+.3f}')
    check(effectifs[-1] < effectifs[0] / 3, 'C: saturation (effectif final < tiers du premier)')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 870:
        failures.append(f'nombre de contrôles {count} au lieu de 870')
    for f in failures[:8]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
