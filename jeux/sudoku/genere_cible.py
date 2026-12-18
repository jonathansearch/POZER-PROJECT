#!/usr/bin/env python3
"""Generateur a difficulte CIBLEE : on creuse au maximum, puis on remet des indices
   jusqu'a atteindre la bande de difficulte demandee."""
import random
import sys
from sudoku import CELLULES, compte, gel, affiche, grille_complete


def branchements(grille, limite=2):
    from mesure import compte_avec_recherche
    n, br = compte_avec_recherche(grille, limite)
    return (n, br)


def creuse_max(rnd):
    """Creuse jusqu'a ce qu'aucun indice ne puisse etre retire en gardant l'unicite."""
    g = grille_complete(rnd)
    change = True
    while change:
        change = False
        ordre = CELLULES[:]
        rnd.shuffle(ordre)
        for (r, c) in ordre:
            if g[r][c] == 0:
                continue
            v = g[r][c]
            g[r][c] = 0
            n, _ = compte(g, limite=2)
            if n != 1:
                g[r][c] = v
            else:
                change = True
    return g


def remonte(g, cible, rnd):
    """Remet des indices jusqu'a ce que la difficulte descende a la cible."""
    g = [list(r) for r in g]
    while True:
        n, br = branchements(g)
        if br <= cible:
            return g, br
        vides = [cel for cel in CELLULES if g[cel[0]][cel[1]] == 0]
        if not vides:
            return g, br
        rnd.shuffle(vides)
        meilleur = None
        for cel in vides[:12]:
            # valeur de la solution unique
            gg = [list(r) for r in g]
            sol = resout(gg)
            if sol is None:
                continue
            gg[cel[0]][cel[1]] = sol[cel]
            n2, br2 = branchements(gg)
            if n2 != 1:
                continue
            if meilleur is None or br2 < meilleur[0]:
                meilleur = (br2, cel, sol[cel])
        if meilleur is None:
            return g, br
        _, cel, v = meilleur
        g[cel[0]][cel[1]] = v


def resout(g):
    from sudoku import candidats, propage
    grille = [list(r) for r in g]

    def rec(grille):
        cand = candidats(grille)
        cand, _, contra = propage(cand)
        if contra:
            return None
        if all(cand[cel] & (cand[cel] - 1) == 0 for cel in CELLULES):
            return {cel: cand[cel].bit_length() for cel in CELLULES}
        cel = min((c for c in CELLULES if cand[c] & (cand[c] - 1)),
                  key=lambda c: bin(cand[c]).count('1'))
        for val in range(1, 10):
            if cand[cel] & (1 << (val - 1)):
                gg = [list(r) for r in grille]
                gg[cel[0]][cel[1]] = val
                r = rec(gg)
                if r:
                    return r
        return None

    return rec(grille)


def main():
    rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 20261216)
    cibles = [0, 1, 2, 3, 5]
    print('=== ratiss-puzzles : generateur a difficulte ciblee ===\n')
    for cible in cibles:
        g = creuse_max(rnd)
        g, br = remonte(g, cible, rnd)
        indices = sum(1 for cel in CELLULES if g[cel[0]][cel[1]])
        n, br2 = branchements(g)
        print(f'--- cible {cible} : obtenu {br2} branchement(s), {indices} indices, '
              f'gel {gel(g):.3f}, unicite {"OK" if n == 1 else "ECHEC"} ---')
        print(affiche(g))
        print()


if __name__ == '__main__':
    main()
