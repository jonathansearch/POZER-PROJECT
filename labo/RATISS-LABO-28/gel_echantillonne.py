#!/usr/bin/env python3
"""Cycle 28 : lire le gel sans énumérer — convergence de l'estimateur de backbone."""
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


def solutions(cl, n):
    return [a for a in product([False, True], repeat=n)
            if all(any(a[v] == s for v, s in c) for c in cl)]


def backbone(sols, n):
    if not sols:
        return 0.0
    return sum(1 for v in range(n) if len({s[v] for s in sols}) == 1) / n


def estimes_imbriques(sols, n, ks, rnd):
    """Un seul tirage, puis les préfixes : l'estimateur ajoute, il ne retire pas."""
    kmax = max(ks)
    tir = rnd.sample(sols, min(kmax, len(sols)))
    out = {}
    for k in ks:
        sous = tir[:min(k, len(tir))]
        out[k] = sum(1 for v in range(n) if len({s[v] for s in sous}) == 1) / n
    return out


def walksat(cl, n, rnd, max_flips):
    affect = [rnd.choice([False, True]) for _ in range(n)]
    occ = {v: [k for k, c in enumerate(cl) if any(x == v for x, _ in c)] for v in range(n)}

    def sats(k):
        return any(affect[x] == t for x, t in cl[k])

    sat = [sats(k) for k in range(len(cl))]
    for f in range(max_flips):
        unsat = [k for k in range(len(cl)) if not sat[k]]
        if not unsat:
            return tuple(affect)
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
    if len(xs) < 4:
        return 0.0
    rx, ry = rang(xs), rang(ys)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    dx = sum((a - mx) ** 2 for a in rx) ** 0.5
    dy = sum((b - my) ** 2 for b in ry) ** 0.5
    return num / (dx * dy) if dx and dy else 0.0


def main():
    rnd = random.Random(20261216)
    densites = [4.0, 4.5, 5.0, 5.5]
    ks = [1, 2, 4, 8, 16, 32]
    donnees = {d: {k: ([], []) for k in ['exact'] + ks} for d in densites}
    couches = [0]
    for n in range(10, 15):
        for d in densites:
            m = int(round(d * n))
            for _ in range(10):
                cl = instance(n, m, rnd)
                sols = solutions(cl, n)
                if not sols:
                    continue
                exact = backbone(sols, n)
                f = walksat(cl, n, rnd, 10 * n)
                if f is None:
                    continue
                temps = sum(1 for _ in range(1))
                _, pas = None, None
                # temps de relaxation mesuré par une course réussie
                t, ok = 0, False
                affect = [rnd.choice([False, True]) for _ in range(n)]
                tt = walksat_count(cl, n, rnd, 10 * n)
                if tt is None:
                    continue
                temps, ok = tt
                couches[0] += 1
                donnees[d]['exact'][0].append(exact)
                donnees[d]['exact'][1].append(temps)
                precedente = None
                estimes = estimes_imbriques(sols, n, ks, rnd)
                for k in ks:
                    e = estimes[k]
                    check(e >= exact - 1e-12, f'A n={n} d={d} k={k}: est < exact')
                    if precedente is not None:
                        check(e <= precedente + 1e-12, f'B n={n} d={d} k={k}: non décroissant')
                    precedente = e
                    donnees[d][k][0].append(e)
                    donnees[d][k][1].append(temps)

    print('δ      | exact |  k=1  |  k=2  |  k=4  |  k=8  | k=16  | k=32')
    ecarts = []
    for d in densites:
        ligne = f'{d:4.1f}   | {spearman(*donnees[d]["exact"]):+.3f} |'
        for k in ks:
            ligne += f' {spearman(*donnees[d][k]):+.3f} |'
        print(ligne)
        rho_ex = spearman(*donnees[d]['exact'])
        rho_1 = spearman(*donnees[d][1])
        rho_32 = spearman(*donnees[d][32])
        if abs(rho_ex) > 1e-9:
            ecarts.append((d, abs(rho_32 - rho_ex) <= abs(rho_1 - rho_ex) + 1e-9))
    for d, ok in ecarts:
        check(ok, f'C d={d}: k=32 plus proche de l exact que k=1')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    attendu = 11 * couches[0] + len(ecarts)
    if count != attendu:
        failures.append(f'nombre de contrôles {count} au lieu de {attendu}')
    for f in failures[:8]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


def walksat_count(cl, n, rnd, max_flips):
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
        v = rnd.choice(cl[k])[0] if rnd.random() < 0.3 else cl[k][0][0]
        affect[v] = not affect[v]
        for j in occ[v]:
            sat[j] = sats(j)
    return max_flips, False


if __name__ == '__main__':
    main()
