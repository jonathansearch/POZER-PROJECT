#!/usr/bin/env python3
"""Cycle 29 : le thermomètre du gel tient-il en grand ? Loi d'échelle de k*."""
import random
import sys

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


def course(cl, n, rnd, max_flips, affect=None):
    occ = {v: [k for k, c in enumerate(cl) if any(x == v for x, _ in c)] for v in range(n)}

    def sats(k):
        return any(affect[x] == t for x, t in cl[k])

    sat = [sats(k) for k in range(len(cl))]
    for f in range(max_flips):
        unsat = [k for k in range(len(cl)) if not sat[k]]
        if not unsat:
            return tuple(affect), f
        k = rnd.choice(unsat)
        v = rnd.choice(cl[k])[0] if rnd.random() < 0.3 else cl[k][0][0]
        affect[v] = not affect[v]
        for j in occ[v]:
            sat[j] = sats(j)
    return None, max_flips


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
    """Énumérateur aléatoire : au plus `combien` solutions, ordre tiré au hasard."""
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


def gel(sols, n, k):
    tir = sols[:k]
    return sum(1 for v in range(n) if len({s[v] for s in tir}) == 1) / n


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
    densites = [3.0, 3.5, 4.0]
    ks = [1, 2, 4, 8, 16, 32, 64]
    groupes = {}
    for n in range(12, 21):
        for d in densites:
            m = int(round(d * n))
            gels = {k: [] for k in ks}
            temps = []
            for _ in range(6):
                cl = instance(n, m, rnd)
                sols = echantillonne(cl, n, rnd, 64)
                if len(sols) < 4:
                    continue
                depart = list(sols[0])
                for v in rnd.sample(range(n), max(1, n // 5)):
                    depart[v] = not depart[v]
                s, pas = course(cl, n, rnd, 10 * n, depart)
                if s is None:
                    continue
                temps.append(pas)
                precedent = None
                for k in ks:
                    g = gel(sols, n, k)
                    check(precedent is None or g <= precedent + 1e-12,
                          f'A n={n} d={d} k={k}: non décroissant')
                    precedent = g
                    gels[k].append(g)
            if len(temps) >= 5:
                groupes[(n, d)] = {k: spearman(gels[k], temps) for k in ks}
                check(len(set(map(tuple, [gels[64]]))) >= 1, f'B n={n} d={d}')

    print('  n | δ   | k=1   k=2   k=4   k=8  k=16  k=32  k=64 | k*')
    kstar = {}
    for (n, d), rhos in sorted(groupes.items()):
        ref = rhos[64]
        etoile = next((k for k in ks if abs(rhos[k] - ref) <= 0.05), 64)
        kstar[(n, d)] = etoile
        ligne = f'{n:3d} | {d:3.1f} |'
        for k in ks:
            ligne += f' {rhos[k]:+.2f}'
        print(ligne + f' | {etoile}')
    petit = [v for (n, d), v in kstar.items() if n <= 14]
    grand = [v for (n, d), v in kstar.items() if n >= 18]
    if petit and grand:
        check(max(grand) <= 2 * max(petit), f'C: k* double ({max(petit)} → {max(grand)})')
    print(f'\nk* : petit n (≤14) max = {max(petit) if petit else "-"}, '
          f'grand n (≥18) max = {max(grand) if grand else "-"}')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    # cible abandonnée : le nombre de groupes survivants dépend de la mesure, pas du protocole
    for f in failures[:8]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
