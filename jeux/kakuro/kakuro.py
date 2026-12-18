#!/usr/bin/env python3
"""ratiss-puzzles : kakuro comme une couche.

Section de RATISS : les QUANTITES (la rotation simple : la somme ne change pas).
  - points      : les cellules d'une piste
  - polarites   : les chiffres 1..9, sans repetition dans une piste
  - couche      : les pistes (somme cible) et leurs intersections
  - gel         : les cellules dont le chiffre est force par propagation
"""
import random
import sys
from itertools import combinations, permutations

CHIFFRES = list(range(1, 10))


def sequences(longueur, somme):
    """Toutes les suites de `longueur` chiffres distincts sommant a `somme`."""
    out = []
    for comb in combinations(CHIFFRES, longueur):
        if sum(comb) != somme:
            continue
        for perm in permutations(comb):
            out.append(perm)
    return out


def cache(longueur, somme):
    return sequences(longueur, somme)


def propage(pistes, cand):
    """Propagation : chaque piste elimine les chiffres impossibles. Rend (cand, contradiction)."""
    change = True
    while change:
        change = False
        for piste in pistes:
            seqs = cache(len(piste['cellules']), piste['somme'])
            vivantes = []
            for s in seqs:
                if all(s[i] in cand[cel] for i, cel in enumerate(piste['cellules'])):
                    vivantes.append(s)
            if not vivantes:
                return cand, True
            for i, cel in enumerate(piste['cellules']):
                possibles = {s[i] for s in vivantes}
                if possibles != cand[cel]:
                    cand[cel] = possibles
                    change = True
                    if not possibles:
                        return cand, True
    return cand, False


def gel(pistes, cand):
    total = len(cand)
    return sum(1 for c in cand.values() if len(c) == 1) / total if total else 0.0


def resout(pistes, cand=None, limite=1):
    """Compte les solutions jusqu'a `limite`, et les branchements necessaires."""
    cellules = sorted({cel for p in pistes for cel in p['cellules']})
    branchements = [0]

    def rec(cand):
        cand, contra = propage(pistes, cand)
        if contra:
            return 0
        libres = [c for c in cellules if len(cand[c]) > 1]
        if not libres:
            return 1
        branchements[0] += 1
        cel = min(libres, key=lambda c: len(cand[c]))
        total = 0
        for v in sorted(cand[cel]):
            c2 = {k: set(v2) for k, v2 in cand.items()}
            c2[cel] = {v}
            total += rec(c2)
            if total >= limite:
                return total
        return total

    c0 = {c: set(CHIFFRES) for c in cellules} if cand is None else cand
    return rec(c0), branchements[0]


def construit(rnd, pistes_def):
    """On tire d'abord une SOLUTION, puis on lit les sommes. Jamais l'inverse."""
    cellules = sorted({c for p in pistes_def for c in p})
    sol = None
    for _ in range(500):
        essai = {c: rnd.randint(1, 9) for c in cellules}
        if all(len({essai[c] for c in p}) == len(p) for p in pistes_def):
            sol = essai
            break
    if sol is None:
        return None
    pistes = [{'cellules': p, 'somme': sum(sol[c] for c in p)} for p in pistes_def]
    return pistes, sol


def resout_aleatoire(pistes, cand, rnd):
    cellules = sorted({cel for p in pistes for cel in p['cellules']})

    def rec(cand):
        cand, contra = propage(pistes, cand)
        if contra:
            return None
        libres = [c for c in cellules if len(cand[c]) > 1]
        if not libres:
            return {c: next(iter(cand[c])) for c in cellules}
        cel = min(libres, key=lambda c: len(cand[c]))
        vals = sorted(cand[cel])
        rnd.shuffle(vals)
        for v in vals:
            c2 = {k: set(v2) for k, v2 in cand.items()}
            c2[cel] = {v}
            r = rec(c2)
            if r:
                return r
        return None

    return rec(cand)


# chaine de pistes de 2 cellules : c'est la disposition qui donne des puzzles UNIQUES
# (les grilles carrees lignes+colonnes sont toujours sous-determinees : 0/30 uniques)
PISTES = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6]]


def main():
    rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 20261216)
    print('=== ratiss-puzzles : kakuro ===\n')
    for essai in range(20):
        r = construit(rnd, PISTES)
        if r is None:
            continue
        pistes, sol = r
        n, br = resout(pistes)
        cellules = sorted({c for p in pistes for c in p['cellules']})
        cand = {c: set(CHIFFRES) for c in cellules}
        cand, _ = propage(pistes, cand)
        print(f'sommes : {[p["somme"] for p in pistes]}')
        print(f'  solutions : {n} | gel : {gel(pistes, cand):.3f} | branchements : {br}')
        print(f'  solution  : {[sol[c] for c in cellules]}')
        return


if __name__ == '__main__':
    main()
