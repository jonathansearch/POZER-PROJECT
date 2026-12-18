#!/usr/bin/env python3
"""Campagne logigramme : parmi les puzzles UNIQUES, le gel discrimine-t-il encore ?"""
import random
import sys
from collections import Counter
from logigramme import genere, resout, gel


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
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    lignes = []
    for _ in range(N):
        r = genere(rnd)
        if r is None:
            continue
        indices, sol = r
        n, br, dom = resout(indices, limite=2)
        if n != 1:
            continue
        lignes.append((len(indices), gel(dom), br))
    print(f'{len(lignes)} puzzles UNIQUES generes\n')
    print('indices | gel   | branchements | combien')
    print('--------+-------+--------------+--------')
    par_ind = {}
    for ind, g, br in lignes:
        par_ind.setdefault(ind, []).append((g, br))
    for ind in sorted(par_ind):
        sel = par_ind[ind]
        print(f'{ind:7d} | {sum(x[0] for x in sel)/len(sel):.3f} | '
              f'{sum(x[1] for x in sel)/len(sel):12.2f} | {len(sel):7d}')
    gs = [x[1] for x in lignes]
    bs = [x[2] for x in lignes]
    print(f'\ngel : min {min(gs):.2f}, median {sorted(gs)[len(gs)//2]:.2f}, max {max(gs):.2f}')
    print(f'puzzles ou le gel est TOTAL (1.000) : {sum(1 for g in gs if g >= 0.999)}/{len(gs)}')
    print(f'puzzles sans aucun branchement      : {sum(1 for b in bs if b == 0)}/{len(bs)}')
    print(f'correlation (indices, branchements) : {spearman([x[0] for x in lignes], bs):+.3f}')
    if len(set(gs)) > 1:
        print(f'correlation (gel, branchements)     : {spearman(gs, bs):+.3f}')
    else:
        print('correlation (gel, branchements)     : INDEFINIE (gel constant)')


if __name__ == '__main__':
    main()
