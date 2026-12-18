#!/usr/bin/env python3
"""ratiss-applications : tests combinatoires t-wise comme une couche.

Section de RATISS : les CONTRAINTES INDUSTRIELLES.
  - points    : les parametres (colonnes)
  - polarites : les valeurs possibles de chaque parametre
  - couche    : les tuples a couvrir (les "triangles" sont les paires si t=2)
  - densite   : t (la force)
  - objectif  : couvrir TOUS les t-tuples avec le moins de lignes
"""
import itertools
import random
import sys


def tous_les_tuples(k, v, t):
    """Tous les t-tuples a couvrir : C(k,t) positions x v^t valeurs."""
    return itertools.combinations(range(k), t), v ** t


def tuples_de(ligne, t, k):
    out = set()
    for pos in itertools.combinations(range(k), t):
        out.add((pos, tuple(ligne[i] for i in pos)))
    return out


def genere(k, v, t, rnd, essais=200):
    """Couverture gloutonne : a chaque etape, la ligne qui couvre le plus de neuf."""
    total = len(list(itertools.combinations(range(k), t))) * v ** t
    couverts = set()
    lignes = []
    while len(couverts) < total:
        meilleure, gain_max = None, -1
        for _ in range(essais):
            cand = tuple(rnd.randrange(v) for _ in range(k))
            gain = len(tuples_de(cand, t, k) - couverts)
            if gain > gain_max:
                meilleure, gain_max = cand, gain
        if gain_max <= 0:
            break
        lignes.append(meilleure)
        couverts |= tuples_de(meilleure, t, k)
    return lignes, couverts, total


def borne_basse(k, v, t):
    """La borne evidente : il faut au moins v^t lignes."""
    return v ** t


def main():
    rnd = random.Random(20261216)
    print('=== couverture t-wise ===\n')
    print('k  | v | t | lignes | v^t | ratio | exhaustif v^k | compression')
    print('---+---+---+--------+-----+-------+---------------+------------')
    for k, v, t in [(6, 2, 2), (6, 2, 3), (8, 2, 2), (8, 2, 3),
                    (6, 3, 2), (8, 3, 2), (10, 3, 2), (6, 4, 2), (8, 4, 2)]:
        lignes, couverts, total = genere(k, v, t, rnd)
        bb = borne_basse(k, v, t)
        exhaustif = v ** k
        print(f'{k:2d} | {v} | {t} | {len(lignes):6d} | {bb:3d} | '
              f'{len(lignes)/bb:5.2f} | {exhaustif:13d} | {exhaustif/len(lignes):10.0f}x')


if __name__ == '__main__':
    main()
