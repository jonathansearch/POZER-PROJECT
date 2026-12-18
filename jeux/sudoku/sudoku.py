#!/usr/bin/env python3
"""ratiss-puzzles : sudoku comme une couche.

La langue RATISS appliquee au sudoku :
  - points     : 729 candidats (cellule, valeur)
  - couche     : les contraintes (ligne, colonne, bloc, unicite)
  - gel        : les cellules forcees par propagation (sans recherche)
  - difficulte : 1 - gel/81, plus le cout de recherche
"""
import random
import sys
from itertools import product

N = 9
CELLULES = [(r, c) for r in range(N) for c in range(N)]
PAIRS = [((r, c), (r2, c2)) for (r, c) in CELLULES for (r2, c2) in CELLULES
         if (r, c) < (r2, c2) and (r == r2 or c == c2 or (r // 3, c // 3) == (r2 // 3, c2 // 3))]


def voisins():
    v = {c: set() for c in CELLULES}
    for a, b in PAIRS:
        v[a].add(b)
        v[b].add(a)
    return v


VOISINS = voisins()
TOUS = 0x1FF


def candidats(grille):
    cand = {}
    for (r, c) in CELLULES:
        if grille[r][c]:
            cand[(r, c)] = 1 << (grille[r][c] - 1)
        else:
            m = TOUS
            for (r2, c2) in VOISINS[(r, c)]:
                if grille[r2][c2]:
                    m &= ~(1 << (grille[r2][c2] - 1))
            cand[(r, c)] = m
    return cand


def propage(cand):
    """Singles + singles caches. Rend (cand, nb_remplis, contradiction)."""
    remplis = 0
    change = True
    while change:
        change = False
        for cel in CELLULES:
            m = cand[cel]
            if m == 0:
                return cand, remplis, True
            if m & (m - 1) == 0:
                if cand[cel] != -1:
                    cand[cel] = m
                for (r2, c2) in VOISINS[cel]:
                    if cand[(r2, c2)] & m:
                        cand[(r2, c2)] &= ~m
                        change = True
        for unite in unites():
            for val in range(1, 10):
                bit = 1 << (val - 1)
                places = [cel for cel in unite if cand[cel] & bit]
                if len(places) == 0:
                    return cand, remplis, True
                if len(places) == 1:
                    cel = places[0]
                    if cand[cel] != bit:
                        cand[cel] = bit
                        for (r2, c2) in VOISINS[cel]:
                            cand[(r2, c2)] &= ~bit
                        change = True
    remplis = sum(1 for cel in CELLULES if cand[cel] & (cand[cel] - 1) == 0)
    return cand, remplis, False


def unites():
    u = []
    for r in range(N):
        u.append([(r, c) for c in range(N)])
    for c in range(N):
        u.append([(r, c) for r in range(N)])
    for br in range(3):
        for bc in range(3):
            u.append([(br * 3 + i, bc * 3 + j) for i in range(3) for j in range(3)])
    return u


UNITES = unites()


def compte(grille, limite=2):
    """Compte les solutions, jusqu'a `limite`. Rend (nb, noeuds)."""
    noeuds = [0]

    def rec(grille):
        noeuds[0] += 1
        cand = candidats(grille)
        cand, _, contradiction = propage(cand)
        if contradiction:
            return 0
        if all(cand[cel] & (cand[cel] - 1) == 0 for cel in CELLULES):
            return 1
        cel = min((c for c in CELLULES if cand[c] & (cand[c] - 1)),
                  key=lambda c: bin(cand[c]).count('1'))
        total = 0
        m = cand[cel]
        for val in range(1, 10):
            if m & (1 << (val - 1)):
                g = [list(row) for row in grille]
                g[cel[0]][cel[1]] = val
                total += rec(g)
                if total >= limite:
                    return total
        return total

    return rec(grille), noeuds[0]


def gel(grille):
    """Fraction de cellules remplies par la seule propagation (sans recherche)."""
    cand = candidats(grille)
    cand, remplis, contradiction = propage(cand)
    return remplis / 81.0


def resout_naif(grille):
    """Solveur naif (backtracking pur) : compte les noeuds. Sert de jauge de difficulte."""
    noeuds = [0]

    def rec(g):
        noeuds[0] += 1
        for (r, c) in CELLULES:
            if g[r][c] == 0:
                for val in range(1, 10):
                    ok = all(g[r2][c2] != val for (r2, c2) in VOISINS[(r, c)])
                    if ok:
                        g[r][c] = val
                        if rec(g):
                            return True
                        g[r][c] = 0
                return False
        return True

    g = [list(row) for row in grille]
    rec(g)
    return noeuds[0]


def grille_complete(rnd):
    g = [[0] * N for _ in range(N)]
    cand = candidats(g)
    ordre = CELLULES[:]
    rnd.shuffle(ordre)

    def rec(cand):
        if all(cand[cel] & (cand[cel] - 1) == 0 for cel in CELLULES):
            return {cel: cand[cel].bit_length() for cel in CELLULES}
        cel = min((c for c in CELLULES if cand[c] & (cand[c] - 1)),
                  key=lambda c: bin(cand[c]).count('1'))
        vals = [v for v in range(1, 10) if cand[cel] & (1 << (v - 1))]
        rnd.shuffle(vals)
        for v in vals:
            c2 = dict(cand)
            c2[cel] = 1 << (v - 1)
            for (r2, c2_) in VOISINS[cel]:
                c2[(r2, c2_)] &= ~(1 << (v - 1))
            c3, _, contra = propage(c2)
            if not contra:
                r = rec(c3)
                if r:
                    return r
        return None

    sol = rec(cand)
    for (r, c), v in sol.items():
        g[r][c] = v
    return g


def genere(rnd, indice_min=30, indice_max=38):
    """Creuse une grille complete en gardant l'unicite."""
    g = grille_complete(rnd)
    ordre = CELLULES[:]
    rnd.shuffle(ordre)
    for (r, c) in ordre:
        if sum(1 for cel in CELLULES if g[cel[0]][cel[1]]) <= indice_min:
            break
        v = g[r][c]
        g[r][c] = 0
        n, _ = compte(g, limite=2)
        if n != 1:
            g[r][c] = v
    return g


def affiche(g):
    lignes = []
    for r in range(N):
        if r and r % 3 == 0:
            lignes.append('------+-------+------')
        row = ''
        for c in range(N):
            if c and c % 3 == 0:
                row += '| '
            row += (str(g[r][c]) if g[r][c] else '.') + ' '
        lignes.append(row)
    return '\n'.join(lignes)


def main():
    rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 20261216)
    print('=== ratiss-puzzles : sudoku ===\n')
    print('Une grille complete :')
    g = grille_complete(rnd)
    print(affiche(g))
    print()
    p = genere(rnd)
    print('Un puzzle genere (unicite verifiee) :')
    print(affiche(p))
    n, noeuds = compte(p, limite=2)
    print(f'\nsolutions : {n} (unicite {"OK" if n == 1 else "ECHEC"})')
    print(f'gel (rempli par propagation seule) : {gel(p):.3f}')
    print(f'difficulte (1 - gel) : {1 - gel(p):.3f}')
    print(f'noeuds du solveur naif : {resout_naif(p)}')


if __name__ == '__main__':
    main()
