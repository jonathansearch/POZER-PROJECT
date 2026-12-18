#!/usr/bin/env python3
"""ratiss-puzzles : mastermind comme une couche.

Section de RATISS : la DEDUCTION.
  - points      : les positions (4)
  - polarites   : les couleurs possibles (6 par position)
  - couche      : les indices (noirs/blancs) donnes par l'adversaire
  - espace des solutions : les codes encore possibles
  - gel         : les positions figees (meme couleur dans tous les codes possibles)
  - grappes     : les bassins de l'espace des codes
  - diametre    : la distance de Hamming maximale entre deux codes possibles
"""
import random
import sys
from itertools import product

POSITIONS = 4
COULEURS = 6
TOUS = list(product(range(COULEURS), repeat=POSITIONS))


def reponse(code, essai):
    """(noirs, blancs) : places justes, couleurs bonnes mal placees."""
    noirs = sum(1 for a, b in zip(code, essai) if a == b)
    reste_code = [c for c, a in zip(code, essai) if a != c]
    reste_essai = [c for c, a in zip(code, essai) if a != c]
    blancs = 0
    for c in set(reste_code):
        blancs += min(reste_code.count(c), reste_essai.count(c))
    return (noirs, blancs)


def consistants(historique):
    """Les codes compatibles avec tous les (essai, reponse) donnes."""
    out = []
    for code in TOUS:
        if all(reponse(code, e) == r for e, r in historique):
            out.append(code)
    return out


def gel(S):
    """Fraction de positions figees (meme couleur dans tous les codes de S)."""
    if not S:
        return 0.0
    figees = sum(1 for i in range(POSITIONS) if len({c[i] for c in S}) == 1)
    return figees / POSITIONS


def grappes(S):
    """Composantes connexes sous changement d'UNE position."""
    idx = {c: i for i, c in enumerate(S)}
    par = list(range(len(S)))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for i, c in enumerate(S):
        for p in range(POSITIONS):
            for v in range(COULEURS):
                if v == c[p]:
                    continue
                t = list(c)
                t[p] = v
                j = idx.get(tuple(t))
                if j is not None:
                    a, b = find(i), find(j)
                    if a != b:
                        par[a] = b
    return len({find(i) for i in range(len(S))})


def diametre(S):
    if len(S) < 2:
        return 0
    return max(sum(1 for a, b in zip(x, y) if a != b)
               for i, x in enumerate(S) for y in S[i + 1:])


def meilleur_essai(S, pool=None):
    """Min-max : l'essai qui minimise le plus grand paquet restant."""
    pool = pool if pool is not None else S
    meilleur, score = None, None
    for e in pool:
        paquets = {}
        for code in S:
            r = reponse(code, e)
            paquets[r] = paquets.get(r, 0) + 1
        pire = max(paquets.values())
        if score is None or pire < score:
            meilleur, score = e, pire
    return meilleur


def joue(code_secret, rnd=None, verbose=False):
    """Joue une partie ; rend la trace [(essai, reponse, |S|, gel, grappes, diametre)]."""
    historique = []
    trace = []
    while True:
        S = consistants(historique)
        if len(S) <= 1:
            return trace, S
        if not historique:
            essai = tuple([0] * POSITIONS)
        else:
            essai = meilleur_essai(S)
        r = reponse(code_secret, essai)
        historique.append((essai, r))
        S2 = consistants(historique)
        trace.append((essai, r, len(S2), gel(S2), grappes(S2), diametre(S2)))
        if r == (POSITIONS, 0):
            return trace, S2


def affiche(code):
    return ' '.join(str(c + 1) for c in code)


def main():
    rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 20261216)
    print('=== ratiss-puzzles : mastermind ===\n')
    print(f'espace des codes : {len(TOUS)} ({COULEURS} couleurs, {POSITIONS} positions)\n')
    secret = tuple(rnd.randrange(COULEURS) for _ in range(POSITIONS))
    print(f'code secret : {affiche(secret)}\n')
    trace, S = joue(secret)
    print('essai   | reponse | |S|  | gel  | grappes | diametre')
    print('--------+---------+------+------+---------+---------')
    for essai, r, n, g, gr, d in trace:
        print(f'{affiche(essai):7s} | {str(r):7s} | {n:4d} | {g:.2f} | {gr:7d} | {d:8d}')
    print(f'\ntrouve en {len(trace)} essais (borne connue pour 4x6 : 5 en pire cas)')


if __name__ == '__main__':
    main()
