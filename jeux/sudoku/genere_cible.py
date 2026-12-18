#!/usr/bin/env python3
"""Generateur a difficulte CIBLEE, par rejet.

Les puzzles durs sont RARES : on ne les construit pas, on les trie.
On genere des puzzles minimaux et on garde ceux dont la difficulte tombe dans la bande visee.
Le taux d'acceptation par bande EST le cout de production.
"""
import random
import sys
from sudoku import CELLULES, compte, gel, affiche, grille_complete
from mesure import compte_avec_recherche


BANDES = [
    ('facile', 0, 0),
    ('moyen', 1, 2),
    ('difficile', 3, 5),
    ('expert', 6, 10 ** 9),
]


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


def bande_de(br):
    for nom, lo, hi in BANDES:
        if lo <= br <= hi:
            return nom
    return 'expert'


def genere_cible(rnd, cible, essais_max=400):
    """Rejette jusqu'a trouver un puzzle dans la bande `cible`. Rend (puzzle, essais utilises)."""
    lo = hi = None
    for nom, a, b in BANDES:
        if nom == cible:
            lo, hi = a, b
    for k in range(1, essais_max + 1):
        g = creuse_max(rnd)
        n, br = compte_avec_recherche(g, limite=2)
        if n == 1 and lo <= br <= hi:
            return g, k
    return None, essais_max


def main():
    rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 20261216)
    if len(sys.argv) > 2 and sys.argv[2] in [b[0] for b in BANDES]:
        g, k = genere_cible(rnd, sys.argv[2])
        if g is None:
            print(f'aucun puzzle trouve pour la bande {sys.argv[2]}')
            return
        n, br = compte_avec_recherche(g, limite=2)
        indices = sum(1 for cel in CELLULES if g[cel[0]][cel[1]])
        print(affiche(g))
        print(f'\nbande {sys.argv[2]} | {indices} indices | gel {gel(g):.3f} | '
              f'{br} branchements | trouve en {k} essai(s)')
        return
    print('=== ratiss-puzzles : generateur a difficulte ciblee ===\n')
    for nom, lo, hi in BANDES:
        g, k = genere_cible(rnd, nom)
        if g is None:
            print(f'--- {nom} : introuvable en {k} essais')
            continue
        n, br = compte_avec_recherche(g, limite=2)
        indices = sum(1 for cel in CELLULES if g[cel[0]][cel[1]])
        print(f'--- {nom} : {br} branchement(s), {indices} indices, gel {gel(g):.3f}, '
              f'trouve en {k} essai(s) ---')
        print(affiche(g))
        print()


if __name__ == '__main__':
    main()
