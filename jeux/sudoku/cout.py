#!/usr/bin/env python3
"""Le COUT de chaque bande de difficulte : combien de puzzles faut-il generer pour en avoir un ?"""
import random
import sys
from collections import Counter
from sudoku import CELLULES, gel
from genere_cible import creuse_max, bande_de
from mesure import compte_avec_recherche


def main():
    rnd = random.Random(20261216)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    lignes = []
    for _ in range(N):
        g = creuse_max(rnd)
        n, br = compte_avec_recherche(g, limite=2)
        if n != 1:
            continue
        lignes.append((br, gel(g), sum(1 for c in CELLULES if g[c[0]][c[1]])))
    c = Counter(bande_de(x[0]) for x in lignes)
    print(f'{len(lignes)} puzzles minimaux generes\n')
    print('bande       | part   | 1 sur  | gel moyen | indices moyens')
    print('------------+--------+--------+-----------+----------------')
    for nom in ('facile', 'moyen', 'difficile', 'expert'):
        k = c.get(nom, 0)
        sel = [x for x in lignes if bande_de(x[0]) == nom]
        part = k / len(lignes)
        print(f'{nom:11s} | {100*part:5.1f}% | {1/part if part else float("inf"):6.1f} | '
              f'{sum(x[1] for x in sel)/len(sel) if sel else 0:9.3f} | '
              f'{sum(x[2] for x in sel)/len(sel) if sel else 0:15.1f}')
    print('\n=> le "1 sur" est le cout : combien de puzzles generer pour en obtenir un de la bande.')


if __name__ == '__main__':
    main()
