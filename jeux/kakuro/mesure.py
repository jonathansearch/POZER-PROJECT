#!/usr/bin/env python3
"""Campagne kakuro : le gel predit-il la difficulte ?
   On retire des pistes pour rendre le puzzle plus libre (moins de contraintes)."""
import random
import sys
from kakuro import PISTES, CHIFFRES, construit, propage, gel, resout


def rang(xs):
    o = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and xs[o[j + 1]] == xs[o[i]]:
            j += 1
        for k in range(i, j + 1):
            r[o[k]] = (i + j) / 2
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
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 120
    lignes = []
    for _ in range(N):
        r = construit(rnd, PISTES)
        if r is None:
            continue
        pistes, sol = r
        # on retire 0 a 3 pistes au hasard : moins de contraintes = plus libre
        k = rnd.choice([0, 0, 1, 1, 2, 3])
        gardees = rnd.sample(pistes, len(pistes) - k)
        cellules = sorted({c for p in gardees for c in p['cellules']})
        cand = {c: set(CHIFFRES) for c in cellules}
        cand, contra = propage(gardees, cand)
        if contra:
            continue
        g = gel(gardees, cand)
        n, br = resout(gardees, limite=2)
        lignes.append((len(gardees), g, br, n))
    print(f'{len(lignes)} puzzles generes\n')
    print('pistes | gel   | branchements | solutions')
    print('-------+-------+--------------+----------')
    for p, g, br, n in lignes[:10]:
        print(f'{p:6d} | {g:.3f} | {br:12d} | {n:9d}')
    print('  ...')
    gs = [x[1] for x in lignes]
    bs = [x[2] for x in lignes]
    print(f'\ncorrelation (gel, branchements) : {spearman(gs, bs):+.3f}')
    print(f'correlation (nb pistes, branchements) : {spearman([x[0] for x in lignes], bs):+.3f}')
    uniques = [x for x in lignes if x[3] == 1]
    print(f'puzzles a solution unique : {len(uniques)}/{len(lignes)}')
    if uniques:
        print(f'  gel moyen (uniques) : {sum(x[1] for x in uniques)/len(uniques):.3f}')
        print(f'  branchements moyens : {sum(x[2] for x in uniques)/len(uniques):.2f}')


if __name__ == '__main__':
    main()
