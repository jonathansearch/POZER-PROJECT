#!/usr/bin/env python3
"""Distribution de difficulte des puzzles MINIMAUX : ou sont les puzzles durs ?"""
import random
import sys
from sudoku import CELLULES, gel
from genere_cible import creuse_max
from mesure import compte_avec_recherche


def main():
    rnd = random.Random(20261216)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 150
    lignes = []
    for _ in range(N):
        g = creuse_max(rnd)
        n, br = compte_avec_recherche(g, limite=2)
        if n != 1:
            continue
        indices = sum(1 for cel in CELLULES if g[cel[0]][cel[1]])
        lignes.append((br, indices, gel(g)))
    print(f'{len(lignes)} puzzles minimaux, tous a solution unique\n')
    print('branchements | nombre | %     | indices moyens | gel moyen')
    print('-------------+--------+-------+-----------------+----------')
    from collections import Counter
    c = Counter(x[0] for x in lignes)
    for br in sorted(c):
        sel = [x for x in lignes if x[0] == br]
        print(f'{br:12d} | {c[br]:6d} | {100*c[br]/len(lignes):4.1f}% | '
              f'{sum(x[1] for x in sel)/len(sel):15.1f} | {sum(x[2] for x in sel)/len(sel):8.3f}')
    durs = [x for x in lignes if x[0] >= 3]
    print(f'\npuzzles "durs" (>= 3 branchements) : {len(durs)}/{len(lignes)} '
          f'({100*len(durs)/len(lignes):.1f}%)')
    if durs:
        print(f'  indices moyens des durs : {sum(x[1] for x in durs)/len(durs):.1f}')
        print(f'  gel moyen des durs      : {sum(x[2] for x in durs)/len(durs):.3f}')
    faciles = [x for x in lignes if x[0] == 0]
    if faciles:
        print(f'  indices moyens des faciles : {sum(x[1] for x in faciles)/len(faciles):.1f}')
        print(f'  gel moyen des faciles      : {sum(x[2] for x in faciles)/len(faciles):.3f}')


if __name__ == '__main__':
    main()
