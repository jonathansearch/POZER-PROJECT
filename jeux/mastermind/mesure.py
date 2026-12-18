#!/usr/bin/env python3
"""Campagne mastermind : les mesures RATISS predisent-elles les essais restants ?
   On joue N parties, on enregistre a chaque etape (gel, grappes, diametre, |S|, essais restants).
"""
import math
import random
import sys
from mastermind import (TOUS, POSITIONS, COULEURS, consistants, gel, grappes,
                        diametre, meilleur_essai, reponse, affiche)


def joue_complet(secret):
    historique = []
    etapes = []
    while True:
        S = consistants(historique)
        if len(S) <= 1:
            break
        essai = tuple([0] * POSITIONS) if not historique else meilleur_essai(S)
        r = reponse(secret, essai)
        historique.append((essai, r))
        S2 = consistants(historique)
        etapes.append({'S': len(S2), 'gel': gel(S2), 'grappes': grappes(S2),
                       'diam': diametre(S2), 'restants': None})
        if r == (POSITIONS, 0):
            break
    for k, e in enumerate(etapes):
        e['restants'] = len(etapes) - k
    return etapes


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
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    toutes = []
    longueurs = []
    for _ in range(N):
        secret = tuple(rnd.randrange(COULEURS) for _ in range(POSITIONS))
        et = joue_complet(secret)
        longueurs.append(len(et))
        toutes.extend(et)
    print(f'{N} parties jouees, {len(toutes)} etapes au total\n')
    from collections import Counter
    c = Counter(longueurs)
    print('longueur des parties :', dict(sorted(c.items())))
    print(f'moyenne : {sum(longueurs)/len(longueurs):.2f} essais\n')
    for nom, cle in [('gel', 'gel'), ('grappes', 'grappes'), ('diametre', 'diam'),
                     ('log2 |S|', None)]:
        xs = [math.log2(e['S']) if cle is None else e[cle] for e in toutes]
        ys = [e['restants'] for e in toutes]
        print(f'correlation ({nom:9s}, essais restants) : {spearman(xs, ys):+.3f}')
    print()
    for nom, cle in [('gel', 'gel'), ('grappes', 'grappes'), ('diametre', 'diam')]:
        xs = [e[cle] for e in toutes]
        ys = [math.log2(e['S']) for e in toutes]
        print(f'correlation ({nom:9s}, log2 |S|)      : {spearman(xs, ys):+.3f}')
    print('\n--- exemple de trace (derniere partie) ---')
    print('|S|    | gel  | grappes | diam | restants')
    for e in et:
        print(f"{e['S']:6d} | {e['gel']:.2f} | {e['grappes']:7d} | {e['diam']:4d} | {e['restants']:8d}")


if __name__ == '__main__':
    main()
