#!/usr/bin/env python3
"""Campagne : la mesure RATISS suit-elle la difficulte reelle du sudoku ?
   gel        = fraction remplie par propagation seule (le "gratuit")
   recherche  = noeuds de branchement necessaires apres propagation
   difficulte = 1 - gel, et le cout de recherche
"""
import random
import sys
from sudoku import (CELLULES, VOISINS, candidats, propage, compte, gel, genere,
                    affiche, grille_complete)


def compte_avec_recherche(grille, limite=2):
    """Compte les solutions en propageant, et compte les NOEUDS DE BRANCHEMENT."""
    branchements = [0]

    def rec(grille):
        cand = candidats(grille)
        cand, _, contra = propage(cand)
        if contra:
            return 0
        if all(cand[cel] & (cand[cel] - 1) == 0 for cel in CELLULES):
            return 1
        branchements[0] += 1
        cel = min((c for c in CELLULES if cand[c] & (cand[c] - 1)),
                  key=lambda c: bin(cand[c]).count('1'))
        total = 0
        for val in range(1, 10):
            if cand[cel] & (1 << (val - 1)):
                g = [list(row) for row in grille]
                g[cel[0]][cel[1]] = val
                total += rec(g)
                if total >= limite:
                    return total
        return total

    n = rec(grille)
    return n, branchements[0]


def main():
    rnd = random.Random(20261216)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 120
    lignes = []
    for _ in range(N):
        p = genere(rnd)
        n, br = compte_avec_recherche(p, limite=2)
        if n != 1:
            continue
        indices = sum(1 for cel in CELLULES if p[cel[0]][cel[1]])
        g = gel(p)
        lignes.append((indices, g, br))
    print(f'{len(lignes)} puzzles generes, tous a solution unique\n')
    print('indices | gel   | branchements')
    print('--------+-------+-------------')
    for ind, g, br in lignes[:12]:
        print(f'{ind:7d} | {g:.3f} | {br:12d}')
    print('  ...')
    # correlation de rang entre gel et branchements
    def rang(xs):
        o = sorted(range(len(xs)), key=lambda i: xs[i])
        r = [0.0]*len(xs); i = 0
        while i < len(o):
            j = i
            while j+1 < len(o) and xs[o[j+1]] == xs[o[i]]: j += 1
            for k in range(i, j+1): r[o[k]] = (i+j)/2
            i = j+1
        return r
    gs = [x[1] for x in lignes]; bs = [x[2] for x in lignes]
    rg, rb = rang(gs), rang(bs)
    mg = sum(rg)/len(rg); mb = sum(rb)/len(rb)
    num = sum((a-mg)*(b-mb) for a,b in zip(rg,rb))
    den = (sum((a-mg)**2 for a in rg)**0.5)*(sum((b-mb)**2 for b in rb)**0.5)
    rho = num/den if den else 0.0
    print(f'\ncorrelation de rang (gel, branchements) : {rho:+.3f}')
    print(f'  -> {"le gel predit la facilite" if rho < -0.2 else "le gel NE predit PAS"}')
    nb0 = sum(1 for x in lignes if x[2] == 0)
    print(f'puzzles resolus par propagation seule (0 branchement) : {nb0}/{len(lignes)}')
    print(f'branchements : min {min(bs)}, median {sorted(bs)[len(bs)//2]}, max {max(bs)}')


if __name__ == '__main__':
    main()
